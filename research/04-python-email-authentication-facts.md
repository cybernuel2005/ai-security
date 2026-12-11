# Python's standard library and email authentication — what it covers, what it doesn't

**Resolves:** [What can Python's standard library tell us about email authentication?](../issues/09-stdlib-email-authentication.md)
**Checked:** 2026-12-11. Sources are primary: CPython 3.11 docs, the RFCs themselves, PyPI/GitHub project metadata, Google and Microsoft documentation.
**Version note:** the machine here has CPython **3.14.5**, not 3.11, so every behaviour below marked *(measured)* was run on 3.14.5 and quoted against the 3.11 docs. Where the two differ, it is said so.

---

## 1. `email.parser` and `email.policy`: raw headers versus parsed forms

`email.parser.BytesParser` is the entry point for a file, because a `.eml` is bytes and headers may not be ASCII ([`email.parser`](https://docs.python.org/3.11/library/email.parser.html)).

Two policies matter ([`email.policy`](https://docs.python.org/3.11/library/email.policy.html)):

| | `policy.compat32` — the parser's default | `policy.default` — `EmailPolicy` |
| :-- | :-- | :-- |
| `msg['Authentication-Results']` | plain `str`; **folding kept** as `\r\n ` | header object (`_UnstructuredHeader`); `str()` **unfolds** to single spaces |
| `msg['From']` | `str` | `_UniqueAddressHeader`, with `.addresses` → `Address(display_name, username, domain)` |
| defects | recorded, silently ignored | recorded on `msg.defects` |

Measured on a folded `Authentication-Results` plus a folded `DKIM-Signature`: `compat32` returns `'mx.google.com;\r\n dkim=pass …'` while `policy.default` returns `'mx.google.com; dkim=pass …'`. **Both** policies preserve the source text in `raw_items()`, but that method is documented only in the source as *"an 'internal' API, intended only for use by a generator"* ([`Lib/email/message.py`](https://github.com/python/cpython/blob/3.11/Lib/email/message.py)) — it does not appear in the 3.11 `email.message` reference page at all, which I checked.

**The policy that preserves what a signature needs does not exist.** RFC 6376 requires the hashed header to be presented exactly as transmitted, folding included ([RFC 6376 §3.4.1, §3.7](https://www.rfc-editor.org/rfc/rfc6376.html)). Re-serialisation is not byte-exact *(measured)*:

- 8-bit header `Subject: caf\xe9` comes back as `Subject: =?unknown-8bit?q?caf=E9?=`
- LF-only input is normalised to CRLF; `compat32` emits LF where the file had CRLF
- `policy.default` sets `refold_source='long'`, so any source line over `max_line_length` is **refolded** on output ([docs](https://docs.python.org/3.11/library/email.policy.html))

So: read the file as `bytes`, keep those bytes, and slice the header block yourself if a signature ever has to be checked. Do not round-trip through `as_bytes()`.

Two silent traps a beginner will hit *(measured)*:

```python
# a header line with no colon is not an error; it ends the header block
m = BytesParser(policy=policy.default).parsebytes(b"X-No-Colon\r\nSubject: x\r\n\r\nbody")
m.defects      # [MissingHeaderBodySeparatorDefect]
list(m.items())  # []  <- every header vanished
```

`email.utils.parseaddr` / `getaddresses` are the *legacy* API: they do not decode RFC 2047 encoded words, and a two-address string returns `('', '')` *(measured: `parseaddr("alice@example.com, bob@example.org")` → `('', '')`)*. Since 3.11.10 they reject malformed input by default (`strict=True`), which changes behaviour between patch releases ([`email.utils`](https://docs.python.org/3.11/library/email.utils.html)). Use `policy.default` and `msg['From'].addresses` instead ([`email.headerregistry`](https://docs.python.org/3.11/library/email.headerregistry.html)).

---

## 2. `Authentication-Results` — standardised, and forgeable

RFC 8601 defines it: `authserv-id`, optional version, then `method=result` statements each carrying optional `reason=` and `ptype.property=value` data ([RFC 8601 §2.1–2.3](https://www.rfc-editor.org/rfc/rfc8601.html)). It is a **trace field**: "added at the top of the message as it transits MTAs" (§2.1). Result vocabularies are per method — DKIM adds `none/pass/fail/policy/neutral/temperror/permerror` (§2.7.1), SPF adds `smtp.mailfrom`/`smtp.helo` properties (§2.7.2).

The consequence that matters for a triage tool: **any sender can write this header.** RFC 8601 §1.2 defines a trust boundary and says trust "is entirely a local matter"; §4.1 says the header's position tells you how far away the check was done. A `.eml` can contain an `Authentication-Results: mx.google.com; … pass` line the attacker typed. Rule for v1: trust only the *top-most* `Authentication-Results` whose `authserv-id` belongs to a provider you recognise, and report a lower one as untrusted, never as evidence.

Microsoft, from [Anti-spam message headers](https://learn.microsoft.com/en-us/defender-office-365/message-headers-eop-mdo):

```
Authentication-Results: spf=fail (sender IP is 198.51.100.77) smtp.mailfrom=fabrikam.com;
 dkim=none; dmarc=fail action=quarantine header.from=fabrikam.com; compauth=fail reason=000
```

- Fields documented per method: `spf=… smtp.mailfrom=`, `dkim=… header.d=`, `dmarc=… action=… header.from=`, plus **`compauth`** with a 3-digit `reason` — Microsoft-proprietary, not RFC 8601 ([email-auth SecOps guide](https://learn.microsoft.com/en-us/defender-office-365/email-auth-sec-ops-guide)).
- Microsoft's own values leak vendor meaning: `dmarc=bestguesspass`, `action=oreject`, `reason=000` (explicit auth failed), `reason=001` (implicit failed), `reason=6xx` (intra-org spoof).
- That page still cites **RFC 7001**, which RFC 8601 obsoleted in 2019. Vendor docs lag the standard; parse permissively.

Google documents *where* to look, not the exact grammar: "Show original" then find `Authentication-Results`, and only the DKIM result should read "something like **DKIM=pass** or **DKIM=OK**" — i.e. formatting varies by receiving service ([troubleshoot DKIM](https://knowledge.workspace.google.com/admin/security/troubleshoot-dkim-issues), [trace an email](https://support.google.com/mail/answer/29436)). Two Google-specific facts worth encoding: Gmail evaluates **only the first five DKIM signatures** in the header, and Gmail uses **ARC** ([RFC 8617](https://www.rfc-editor.org/rfc/rfc8617.html)) — if ARC shows the message previously failed authentication, "Gmail treats the message as unauthenticated" ([check if authenticated](https://support.google.com/mail/answer/180707), [ARC](https://support.google.com/a/answer/13198639)). ARC's `ARC-Authentication-Results` repeats the RFC 8601 syntax with an `i=` instance tag.

Practical extraction shape: split the value on `;`, treat the first token as `authserv-id`, and match `\b(dkim|spf|dmarc|arc|compauth)=(\w+)` per segment. It is unstructured text — `email` gives you no help and no type for it.

---

## 3. DMARC alignment is string arithmetic, plus one data file

**The standard moved.** [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) (May 2026, Standards Track) obsoletes RFC 7489 *and* RFC 9091; [RFC 9990](https://www.rfc-editor.org/rfc/rfc9990.html) replaces the aggregate-report spec. The `pct`, `rf` and `ri` tags are now listed as **historic** in RFC 9989's tag table. Most teaching material still cites RFC 7489 — use 9989 for tag semantics.

What alignment actually is ([RFC 9989 §4.4](https://www.rfc-editor.org/rfc/rfc9989.html)): DMARC passes when the **Author Domain** (the RFC 5322 `From` domain) is either identical to an authenticated identifier (**strict**, §3.2.10.2) or shares its **Organizational Domain** with one (**relaxed**, §3.2.10.1). The RFC notes "nearly all Domain Owners have found relaxed alignment sufficient". Its own table:

| Authenticated | Author domain | Result |
| :-- | :-- | :-- |
| `foo.example.com` | `news.example.com` | relaxed pass (both → `example.com`) |
| `foo.example.net` | `news.example.com` | none |

The Organizational Domain comes from the **Public Suffix List** by algorithm (§3.2.14, §4.10): find the longest public suffix, then prepend one label. `a.b.example.co.uk` → `example.co.uk`, not `co.uk`. The RFC warns "no list is guaranteed to be accurate or current".

So the computation is: lowercase both sides, compare `From` domain to each passing `header.d=` / `smtp.mailfrom=` domain, equality first, then organisational domain via PSL. **No library and no crypto is needed for that — only PSL data.** Everything else DMARC needs (the `_dmarc` TXT record, the DKIM public key) is DNS, which is exactly what an offline v1 cannot have. State the limit honestly in the report: *"verdict as recorded by the receiving provider; alignment recomputed locally from recorded domains."*

Also enforce the RFC's precondition: DMARC is undefined for a missing, malformed or **repeated** `From` (§4.4). `msg['From']` silently returns the first; use `get_all('From')` and flag duplicates.

---

## 4. The realistic library candidates

Metadata read from PyPI JSON and each project's own `pyproject.toml`, 2026-12-11.

| Project | Licence | Latest / date | Python | Runtime deps | Offline? | What it actually does |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| [checkdmarc](https://pypi.org/project/checkdmarc/) | Apache-2.0 ([pyproject](https://github.com/domainaware/checkdmarc/blob/main/pyproject.toml)) | 6.0.4, 2026-10-13 | ≥3.10; 3.11 ✓ | **10**: dnspython[doh], httpx, cryptography, pem, expiringdict, publicsuffixlist, pyleri, requests, xmltodict, importlib-resources | **No — DNS only** | Validates live SPF/DMARC/BIMI/MTA-STS **DNS records**. Reads no `.eml`. |
| [parsedmarc](https://pypi.org/project/parsedmarc/) | Apache-2.0 | 11.3.0, 2026-11-11 | ≥3.11; 3.11 ✓ | **11** core; extras pull `azure-identity`, `boto3`, `elasticsearch`, `kafka-python`, `mailsuite[gmail,msgraph]` | Partly | Parses DMARC **aggregate/failure XML reports**, not individual messages. `gmail`/`msgraph`/`elastic` extras are service integrations. |
| [dnspython](https://pypi.org/project/dnspython/) | ISC ([pyproject](https://raw.githubusercontent.com/rthalley/dnspython/main/pyproject.toml)) | 2.9.2, 2026-11-03 | ≥3.11 | **0** (all optional) | No | DNS queries and wire format. The right tool *if* v2 does live lookups. |
| [publicsuffixlist](https://pypi.org/project/publicsuffixlist/) | MPL-2.0 | 1.1.2.20261209 | ≥3.8 | **0** | **Yes** | Pure-Python PSL, ships the list inside the wheel, updater is optional ([README](https://github.com/ko-zu/psl)). |
| [tldextract](https://pypi.org/project/tldextract/) | BSD-3-Clause | 5.4.0, 2026-10-03 | ≥3.10 | **4**: requests, requests-file, filelock, idna | Only with `suffix_list_urls=()` | Splits URLs into subdomain/domain/suffix; fetches the PSL over HTTP by default. |

Two more, for the record: [`dkimpy`](https://pypi.org/project/dkimpy/) (latest 1.1.8, **July 2024** — no release in two years) only verifies signatures, which needs the DNS key; `mail-parser` and friends reimplement the same MIME walk `email` already does.

---

## 5. What a real `.eml` looks like

Format rules, from [RFC 5322](https://www.rfc-editor.org/rfc/rfc5322.html): CRLF line endings; header block, blank line, body (§3.5); each field is "logically a single line" but may be **folded** by inserting CRLF before whitespace (§2.2.3); max 998 characters per line, 78 recommended (§2.1.1). Trace fields (`Return-Path`, `Received`) are defined in §3.6.7. Folding is why a naive `line.split(':')` reader fails: half of a `DKIM-Signature` sits on continuation lines beginning with a space.

Gmail, as a file: the raw text you get from **Show original** ([doc](https://support.google.com/mail/answer/29436)) carries, roughly in this order, `Delivered-To`, `Received`, `X-Received`, `X-Google-Smtp-Source`, `ARC-Seal`, `ARC-Message-Signature`, `ARC-Authentication-Results`, `Return-Path`, `Received-SPF`, `Authentication-Results`, `DKIM-Signature`, `X-Google-DKIM-Signature`, then the author's headers. `X-Google-DKIM-Signature` exists because Gmail re-signs with its own key, typically `d=1e100.net`, *in addition to* the sender's signature — so one message can hold several `DKIM-Signature` and `dkim=` results, and alignment must be checked per signature, not once.

Outlook/Microsoft 365, as a file: same framing plus `X-Forefront-Antispam-Report` (`SFV:`, `CAT:`, `IPV:`) and `X-Microsoft-Antispam` (BCL), documented field by field in the same [anti-spam headers page](https://learn.microsoft.com/en-us/defender-office-365/message-headers-eop-mdo), and an `Authentication-Results` with `compauth`. Microsoft's documented examples are folded mid-field, which is the shape to test against.

**Not verified:** I have no Gmail or Outlook `.eml` in this repo and Google publishes no byte-level sample, so header *ordering* above is from the documented field set and community-posted headers, not from a vendor sample I could diff. The corpus ticket ([08](../issues/08-corpus-supports-five-checks.md)) will produce real files; trust those over this paragraph.

---

## Recommended minimal dependency set for v1

**One dependency, and only if relaxed alignment is recomputed locally.**

- **`publicsuffixlist` ([MPL-2.0](https://github.com/ko-zu/psl), pure Python, no transitive deps, PSL bundled, works offline).** MPL-2.0 is file-level copyleft: it does not reach into your own source files; keep the licence notice with the package.
- Everything else from the **standard library**: `email.parser.BytesParser`, `email.policy`, `email.message`, `email.headerregistry`, plus `urllib.parse` (URL extraction), `ipaddress` (Received-chain IPs), `re`, `json`, `pathlib`.
- Pin `requires-python = ">=3.11"` and read files as bytes.
- If you want a literally zero-dependency v1: ship strict alignment only, plus a "shares a suffix, organisational domain unknown" verdict, and add `publicsuffixlist` when the first `co.uk` case embarrasses you. That is a legitimate trade, not a failure.

Deferred to v2, deliberately: `dnspython` for live `_dmarc`/`_domainkey` lookups, `dkimpy` for signature verification — both only once v1's offline verdicts agree with reality.

## Ruled out for v1, and why

- **`checkdmarc`** — 10 runtime dependencies (httpx, cryptography, pyleri, requests…) for a job that is 100% DNS queries. It validates *records*, not messages, so against a saved `.eml` offline it can do nothing. Also the opposite direction from this tool: it audits a domain you own.
- **`parsedmarc`** — solves DMARC **aggregate XML reporting**, a different problem. `requires-python >=3.11` is fine, but its `all`/`gmail`/`msgraph`/`elastic` extras drag in Azure, boto3 and Microsoft Graph SDKs — a service dependency in a project that must not need a tenant.
- **`dnspython` now** — 0 dependencies and ISC, but with no network it returns nothing. Buy it when v2 needs it, not before.
- **`tldextract`** — 4 dependencies and HTTP fetching of the PSL by default; it is built for URL hostnames, and `publicsuffixlist` does the DMARC job with none of that.
- **`dkimpy`** — signature verification needs the selector's public key from DNS, so it cannot work offline; last release July 2024. Verifying crypto is a v2 feature with a DNS budget attached.
- **Any `mail-parser`-style library** — re-wraps the same RFC 5322 parsing `email` already ships.
- **`policy.compat32` as the working policy** — keeps folding but gives up address objects and hides defects; use `policy.default` for reading, raw bytes for anything signature-adjacent.

## What Emmanuel must understand before writing the parser

1. **Header folding** — a header is one logical line that may be split across physical lines by CRLF + whitespace, so "read until the next line that starts with a non-space" is the actual header loop ([RFC 5322 §2.2.3](https://www.rfc-editor.org/rfc/rfc5322.html)).
2. **The blank line is the boundary** — headers end at the first empty line; everything after it is body, and the body may itself contain blank lines and header-looking text.
3. **Envelope sender vs header `From`** — `Return-Path`/`smtp.mailfrom` is the RFC 5321 MAIL FROM that SPF authenticates, `From` is the RFC 5322 display identity DMARC aligns against, and they are allowed to differ (that difference is itself evidence).
4. **Identifier alignment, relaxed vs strict** — DMARC compares the `From` domain to a passing SPF/DKIM domain, either exactly (strict) or by shared organisational domain from the PSL (relaxed).
5. **Recorded verdict vs your own verdict, and trace-field order** — an `Authentication-Results` line is a claim by whoever wrote it, and a `.eml` cannot prove SPF because SPF depends on the connecting IP; trace fields are prepended in transit, so the top-most is newest and the only one likely written by a server you trust ([RFC 8601 §4.1](https://www.rfc-editor.org/rfc/rfc8601.html)).
6. **Canonicalisation before hashing** — DKIM hashes the *raw* header for `simple` and a lowercased, unfolded, whitespace-collapsed copy for `relaxed`; any parser that normalises while reading has already destroyed the input ([RFC 6376 §3.4](https://www.rfc-editor.org/rfc/rfc6376.html)).
7. **Dot-stuffing and `From ` quoting** — SMTP doubles a leading `.` on a line ([RFC 5321 §4.5.2](https://www.rfc-editor.org/rfc/rfc5321.html)) and mbox files escape `From ` lines, both undone before storage in a proper `.eml`; this is the reason to demand `.eml` and refuse `.mbox` in v1.
8. **Defects are data, not exceptions** — the parser records malformed input in `msg.defects` and keeps going, so a phishing message can legitimately produce zero parseable headers and that must surface as a finding, not a crash.

## Not verified here

- Exact byte-level Gmail and Outlook `.eml` samples (see §5) — no samples available, no vendor publication found.
- Whether Gmail's current raw export still lists ARC before `Received-SPF` in every case; ordering is not contractual and Google does not document it.
- `mx.google.com` as Gmail's `authserv-id` — it appears in Google's own docs only inside third-party/community examples, so treat it as an observation, not a documented constant.
- Long-term behaviour of `parseaddr(strict=…)` across 3.11.x patch levels was read from the docs changelog, not tested on a real 3.11 interpreter.
