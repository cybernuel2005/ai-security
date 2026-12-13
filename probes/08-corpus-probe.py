"""Throwaway probe for ticket 08: can the SpamAssassin corpus judge check one?

Disposable evidence, not product. No tests, no CLI, stdlib only.
Run from the repo root:  python scratch/probe.py
"""

import email
import email.utils
from pathlib import Path
from statistics import mean

CORPUS = Path("scratch")
SAMPLE = 50
AUTH_HEADERS = ("Authentication-Results", "Received-SPF", "DKIM-Signature", "ARC-Seal")
# 2003 spam, 2005 spam, 2003 ham. The 2005 set is here to test "newer helps".
SAMPLE_FOLDERS = ("spam", "spam_2", "easy_ham")


def domain_of(value):
    """Domain part of a From/Return-Path value, or None."""
    if not value:
        return None
    _name, addr = email.utils.parseaddr(value)
    if "@" not in addr:
        return None
    return addr.rsplit("@", 1)[1].lower().strip(">")


def year_of(value):
    """Four-digit year from a raw Date: value, or None."""
    if not value:
        return None
    try:
        return email.utils.parsedate_to_datetime(value).year
    except (TypeError, ValueError):
        return None


def read_message(path):
    """Parse one file. Returns a message, or None if it is not a message.

    The corpus files are mbox-style: line 1 is a 'From ' separator, which the
    parser drops by itself. A file that is not a message ('cmds') comes back
    with no headers at all, so that is the test.
    """
    try:
        msg = email.message_from_bytes(path.read_bytes())
    except Exception:
        return None
    if not msg.keys():
        return None
    return msg


def probe(msg):
    """The eight per-message facts the ticket asks for."""
    auth_results = msg.get_all("Authentication-Results")
    authserv_id = None
    if auth_results:
        authserv_id = auth_results[0].split(";", 1)[0].strip()

    from_domain = domain_of(msg.get("From"))
    return_path_domain = domain_of(msg.get("Return-Path"))

    present = {h: msg.get_all(h) is not None for h in AUTH_HEADERS}
    present["ARC-*"] = any(k.lower().startswith("arc-") for k in msg.keys())

    return {
        "date": msg.get("Date"),
        "year": year_of(msg.get("Date")),
        "authserv_id": authserv_id,
        "present": present,
        "any_auth": any(present.values()),
        "from_domain": from_domain,
        "return_path_domain": return_path_domain,
        "from_matches_return_path": (
            None
            if from_domain is None or return_path_domain is None
            else from_domain == return_path_domain
        ),
        "received_count": len(msg.get_all("Received") or []),
    }


def sample_rows(label):
    """Sorted, then the first SAMPLE real messages. Deterministic on purpose."""
    folder = CORPUS / label
    files = sorted(p for p in folder.iterdir() if p.is_file())
    rows, skipped = [], 0
    for path in files:
        if len(rows) == SAMPLE:
            break
        msg = read_message(path)
        if msg is None:
            skipped += 1
            continue
        rows.append((path.name, probe(msg)))
    return rows, skipped, len(files)


def summarise(label, rows, skipped, total_files):
    n = len(rows)
    years = [r["year"] for _, r in rows if r["year"]]
    mismatches = [r for _, r in rows if r["from_matches_return_path"] is False]
    unknown = [r for _, r in rows if r["from_matches_return_path"] is None]

    print(f"\n{'=' * 62}\n{label.upper()}   sampled {n} of {total_files} files "
          f"({skipped} skipped as not-a-message)\n{'=' * 62}")
    print(f"  messages carrying ANY authentication header : "
          f"{sum(r['any_auth'] for _, r in rows)}/{n}")
    for h in AUTH_HEADERS + ("ARC-*",):
        print(f"    {h:<24} present in {sum(r['present'][h] for _, r in rows)}/{n}")
    print(f"  Authentication-Results present in          : "
          f"{sum(r['authserv_id'] is not None for _, r in rows)}/{n}")
    ids = sorted({r["authserv_id"] for _, r in rows if r["authserv_id"]})
    print(f"    authserv-id values seen                  : {ids if ids else 'none'}")
    if years:
        print(f"  Date year range                            : {min(years)}-{max(years)}")
    print(f"  From: domain != Return-Path: domain        : {len(mismatches)}/{n}")
    print(f"    one side missing (unparsed)              : {len(unknown)}/{n}")
    print(f"  mean Received: hops                        : "
          f"{mean([r['received_count'] for _, r in rows]):.2f}")
    return sum(r["any_auth"] for _, r in rows)


def full_corpus_scan():
    """Same header test over every file, so the verdict is not an artifact of n=50."""
    print(f"\n{'=' * 62}\nFULL CORPUS SCAN (every real message in every folder)\n{'=' * 62}")
    for label in SAMPLE_FOLDERS:
        files = sorted(p for p in (CORPUS / label).iterdir() if p.is_file())
        counts = {h: 0 for h in AUTH_HEADERS + ("ARC-*",)}
        total = 0
        for path in files:
            msg = read_message(path)
            if msg is None:
                continue
            total += 1
            for h in AUTH_HEADERS:
                if msg.get_all(h) is not None:
                    counts[h] += 1
            if any(k.lower().startswith("arc-") for k in msg.keys()):
                counts["ARC-*"] += 1
        print(f"  {label:<10} {total:>5} messages  " +
              "  ".join(f"{h}={counts[h]}" for h in counts))


def main():
    spam_any_auth = None
    for label in SAMPLE_FOLDERS:
        rows, skipped, total_files = sample_rows(label)
        any_auth = summarise(label, rows, skipped, total_files)
        if label == "spam":
            spam_any_auth = any_auth

    full_corpus_scan()

    half = SAMPLE / 2
    verdict = "PASS" if spam_any_auth >= half else "TRIPPED"
    print(f"\n{'=' * 62}\nVERDICT\n{'=' * 62}")
    print(f"  spam sample carrying any auth header : {spam_any_auth}/{SAMPLE}")
    print(f"  kill criterion (fewer than {half:.0f})  : {verdict}")
    print("  " + (
        "Check one is testable against this corpus."
        if verdict == "PASS"
        else "Check one is NOT testable against this corpus. Reshape before code."
    ))


if __name__ == "__main__":
    main()
