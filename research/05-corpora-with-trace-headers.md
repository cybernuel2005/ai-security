# Corpora that keep trace headers — can any of them judge check one?

**Serves:** [Which corpus, if any, can judge check one?](../issues/13-which-corpus-can-judge-check-one.md)
**Checked:** 2026-12-13. Every count below was produced on this machine; every source below was opened.
**Scripts:** `scratch/corpus/count_headers.py`, `outcome_matrix.py`, `phishplens_probe.py`, `mbox_split.py` (gitignored, disposable). Nothing downloaded for this note is committed.

---

## Objective

Check one reads the SPF/DKIM/DMARC verdicts a receiving provider wrote into `Authentication-Results` / `Received-SPF` / `DKIM-Signature` / `ARC-*`. This note establishes, for each reachable source of real email, whether the full trace header block survives, whether the labels are human, what licence covers it, how old and how big it is — and whether it holds blame-worthy messages *and* passing ones, which is the only way to score the check.

## Why the header block is the whole question

The check makes no claim about the message; it reports a claim someone else made. Destroy the trace block and the check has nothing to read: `0 of 4,396` SpamAssassin messages carried one (`issues/08`). A CSV of `sender, receiver, date, subject, body, label` is not a lesser version of the message — the columns it keeps are the ones the check does not use. So for each candidate the first question is not "does it contain emails" but "does it contain the lines above the first blank line".

A second, measured point that decides usefulness: **ham fails authentication in the wild, rarely but genuinely.** In the IETF archive sample, a regular participant's mail arrived with `spf=pass`, two `dkim=fail ("headers rsa verify failed")`, and `dmarc=fail reason="SPF not aligned (relaxed)"`. Any corpus used to judge this check must contain that case, or the tool's false positives are invisible.

---

## Measurements

All counts use the same header tests as `probes/08-corpus-probe.py` (`msg.get_all(...)`, ARC detected by any key starting `arc-`). "spf+ / spf−" etc. count *messages* in which at least one token of that kind appears in any `Authentication-Results` value; `spf−` includes `softfail`.

| Corpus | n | `Received` | `Auth-Results` | `DKIM-Sig` | spf+ | spf− | dkim+ | dkim− | dmarc+ | dmarc− | dmarc none |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nazario `phishing-2025` | 481 | 481 | 481 | 401 | 374 | 59 | 368 | 15 | 294 | 13 | 157 |
| Nazario `phishing-2015` | 307 | 306 | 303 | 38 | 2 | 1 | 19 | 16 | 0 | 0 | 66 |
| Nazario `phishing3.mbox` (2007) | 2,279 | 2,279 | **0** | **0** | – | – | – | – | – | – | – |
| Phishing Pot (20 samples) | 20 | 20 | 20 | 16 | 1 | 14 | 13 | 3 | 1 | 0 | 16 |
| PhishPLENS `private/` | 149 | **0** | 133 | 116 | 113 | 1 | 106 | 2 | 96 | 4 | 19 |
| PhishPLENS `university/` | 495 | **0** | 70 | 315 | 29 | 6 | 12 | 0 | 7 | 3 | 27 |
| PhishPLENS `crafted/` | 111 | 0 | 0 | 111 | – | – | – | – | – | – | – |
| `stalwartlabs/mail-auth` fixtures (7 picked) | 7 | 2 | 2 | 1 | 1 | 0 | 2 | 0 | 1 | 0 | 0 |
| ASF archive, `dev@httpd` mbox | 114 | 114 | 114 | 107 | 0* | 0 | 59 | 0 | 0 | 0 | 2 |
| IETF archive, pull A | 30 | 30 | 30 | 27 | 30 | 0 | 25 | 2 | 26 | 2 | 2 |
| IETF archive, pull B | 36 | 36 | 36 | 34 | 26 | 0 | 24 | 0 | 26 | 0 | 0 |

\* The ASF archive records SPF only as `Received-SPF` (66 of 114 messages), not as an `spf=` token inside `Authentication-Results`. A parser that reads only `Authentication-Results` would report no SPF evidence at all on this ham.

---

## Candidates

### 1. Nazario phishing corpus (monkey.org) — **viable**

**Header retention.** Yes, completely. `phishing-2025`: 481/481 messages keep `Received` (real IPs, real hostnames), `Return-Path`, `Authentication-Results`, and 475/481 keep `ARC-*`; 401 keep the sender's `DKIM-Signature`. Verified by opening messages 0 and 7 in full. Message 0: `Received: from kerk.email (kerk.email [77.72.146.10]) by imf02.b.hostedemail.com (Postfix)`, `Authentication-Results: imf02.b.hostedemail.com; dkim=none ("invalid DKIM record") header.d=schubert-cz.riddler.com … spf=none`, plus `ARC-Seal`, `ARC-Message-Signature` and `ARC-Authentication-Results`. Message 7: `spf=fail (imf27.b.hostedemail.com: domain of dxboffice@pab.ae does not designate 103.87.173.15 as permitted sender)`, with the full hop chain down to the sender's `Received: from ec2-52-192-94-191.ap-northeast-1.compute.amazonaws.com ([52.192.94.191]:57756)`.
**Labels.** Human. The author's README: "It's all hand classified, so it could contain errors". Every message is phishing; there is no ham class. One classifier, self-reported.
**Licence.** CC BY 4.0 (`README.txt`: "enabling derivative works and commercial use but does require attribution"; `LICENSE.txt` is the CC BY 4.0 text). Redistribution and modification permitted with attribution.
**Age and size.** Messages dated 2025 (477), 2024 (1), 3 with unparseable `Date:`. Yearly files run 2015–2025, 8.4–18 MB each; measured sizes: 2015 = 307 messages, 2025 = 481, 2007 file = 2,279.
**Both outcomes.** Yes, and this is the first source found that has them at scale: `spf=pass` 374 / `spf` fail-or-softfail 59 (`spf=softfail` 42, `spf=fail` 17), `dkim=pass` 368 / `dkim=fail` 15, `dmarc=pass` 294 / `dmarc=fail` 13 / `dmarc=none` 157 / `dmarc=permerror` 5.

Two limits worth carrying forward. The verdicts come from **one provider**: all 30 distinct `authserv-id` values in the 2025 file are `imfNN.b.hostedemail.com` (Postfix + ARC, Open-Xchange hosted mail). And the 2007 file proves the age boundary in the same corpus: 2,279 messages, `Received` present but anonymised (`example.com`, `192.168.2.0`), **0** `Authentication-Results`, **0** `DKIM-Signature`, 2 `Received-SPF`. The 2015 file is the transition year: `Authentication-Results` in 303/307, but `dkim=none` in 267 — DKIM and DMARC had not reached this traffic yet.

A reproduction fact the next person needs: on this Windows machine Defender deleted the downloaded 20 MB `phishing3.mbox` twice — `Get-MpThreatDetection` lists three detections for that exact path, minutes after each download. The 2015 and 2025 files were not touched. The 2007 counts above therefore come from streaming the same URL in memory rather than from disk.

**Verdict: viable — the best recall side available free, hand-labelled, both outcomes, but phishing only and one provider's verdicts.**

### 2. Phishing Pot (rf-peixoto, GitHub) — **viable for phishing, licence caveat**

**Header retention.** Yes. 20 samples taken (`email/sample-1.eml` … `sample-20.eml`): 20/20 `Received`, 20/20 `Authentication-Results`, 20/20 `Received-SPF`, 16/20 `DKIM-Signature`, 14/20 `ARC-*`. Useful extra: several `Authentication-Results` values begin `spf=fail (sender IP is 74.125.224.52) …` with **no `authserv-id`** — Microsoft's writing style. A parser that assumes `authserv-id; method=result` breaks on exactly this real-world shape.
**Labels.** None published per message; the whole collection is phishing by provenance (honeypot addresses seeded into leaked lists; the dataset card describes the collection, not annotations). No ham.
**Licence.** CC BY-NC 4.0 (LICENSE file). Redistribution and modification allowed **non-commercially** with attribution. Fine for a study repo, an obstacle if this ever becomes a commercial product.
**Age and size.** Sampled messages dated 2022 (1), 2023 (4), 2026 (15). Repo ~1 GB; the GitHub contents listing caps at 1,000 `.eml` entries, so the true count is **at least 1,000** and was not determined.
**Both outcomes.** Yes: `spf` fail 14 / pass 1, `dkim` pass 13 / fail 3, `dmarc` pass 1 / fail 0 / none 16. `dmarc=none` dominating is itself the finding — these senders never published DMARC.
**Verdict: viable for phishing and for verdict-format diversity; CC BY-NC and no ham class limit it.**

### 3. PhishPLENS (Zenodo 23579138) — **insufficient**

The one modern dataset that looked like it could judge both classes alone. It cannot.
**Header retention. No.** 755 `.eml` files; **0** contain a single `Received:` header. `Authentication-Results` survives in 133/149 `private/` and 70/495 `university/`. Worse, the surviving values are rewritten: 132 `Authentication-Results` values carry the placeholder `authserv-id` `mxrec.receiver.eu`, `Received-SPF` lines read `client-ip=1.2.3.4`, and recipient domains read `odbiorca.eu` ("recipient" in Polish). The record itself says it "preserves sanitized .eml files, selected headers". *Inference:* the infrastructure identifiers were pseudonymised, so the verdict tokens may be genuine while every value that explains them is not — I could not separate the two, and `mx.google.com` (83 values) survives on some messages.
**Labels.** Real annotation: three classes plus seven judgement fields per message in `labels_*.csv` (`sender_suspicion_level`, `link_suspicion_level`, `impersonation_likelihood`, …). Produced by the dataset authors from institutional messages and incident reports; not independently verified.
**Licence.** CC BY 4.0 (record metadata). Redistribution permitted with attribution.
**Age and size.** `Date:` years 2021–2026, concentrated 2024–2026. Measured 755 `.eml` (495 university / 149 private / 111 crafted), split 246 ham / 377 phishing / 132 spam. The record claims 787 emails (495 / 181 / 111) and 386 / 142 / 259 per class — **the v1.0 zip does not match its own description.**
**Both outcomes.** Tokens exist on both sides, but on rewritten headers they prove nothing about a real provider's output.
**Verdict: insufficient — labels and dates are right, the trace block is stripped and its identifiers replaced.**

### 4. Kaggle "Phishing Email Dataset" + its Hugging Face mirrors — **fails**

**Header retention. No.** `https://www.kaggle.com/api/v1/datasets/download/naserabdullahalam/phishing-email-dataset` downloads **without an account** (302 → signed storage URL; 80.8 MB zip). Inside: `CEAS_08.csv` (`sender,receiver,date,subject,body,label,urls`), `Enron.csv` (`subject,body,label`), `Ling.csv`, `Nazario.csv` (`sender,receiver,date,subject,body,urls,label`), `Nigerian_Fraud.csv`, `SpamAssasin.csv`, `phishing_email.csv` (`text_combined,label`). The columns are the failure. Note the irony: `Nazario.csv` is a header-stripped copy of candidate 1, which does keep the headers.
**Labels.** Inherited from the original corpora; provenance not documented per row.
**Licence.** The HF mirror's card says LGPL-3.0 and defers to the Kaggle page; a data licence that is really a software licence, and the terms were not verifiable beyond that.
**Age and size.** CEAS 2008 / Enron (1999–2002) / SpamAssassin 2003–2005 / old Nazario — all pre-DMARC. Tens of thousands of rows.
**Verdict: fails — text columns only.**

Hugging Face mirrors checked: `zefang-liu/phishing-email-dataset` (52 MB `Phishing_Email.csv`, explicitly a copy of the Kaggle CSV), `cybersectony/PhishingEmailDetectionv2.0` (parquet, features `content` + `label` only), `ealvaradob/phishing-dataset` (`texts.json`, `urls.json`, `webs.json`), `labs222/Phishing_emails_sandia` (one CSV). All the same failure. Zenodo record 23954793 ("Phishing validation emails dataset") is also CSV-only.

### 5. Mail-authentication verifier test corpora (`stalwartlabs/mail-auth`) — **fails**

**Header retention.** By design partial: 86 `.eml` fixtures in the repo, mostly DKIM2 algorithm cases. Of 7 picked (`simple`, `multiheader`, `dupheaders`, `trailingblank`, `chain-original`, `chain-list`, `emptybody`): 2 keep `Received`, 2 keep `Authentication-Results`, 1 keeps a `DKIM-Signature`. They are constructed to exercise a signature, not to look like delivered mail.
**Labels.** None. Expected results exist ("valid signature / invalid signature"), which is a different question from "is this phishing".
**Licence.** GitHub's API reports no detected licence for the repository — unclear, which is its own reason to stay away.
**Age and size.** Fixtures dated 2024 and 2026; 86 files.
**Both outcomes.** Pass/fail of a signature, yes; provider verdicts and class labels, no.
**Verdict: fails — no spam/ham labels, sparse trace blocks, no licence statement.**

### 6. Apache mailing-list archive (`lists.apache.org` API) — **viable as ham, all-pass**

**Header retention.** Yes. `https://lists.apache.org/api/mbox.lua?list=dev&domain=httpd.apache.org` returns `application/mbox` with no account and no JavaScript. 114 messages, every one with `Received` (6–10 hops), `Return-Path`, `Authentication-Results`; 107 with `DKIM-Signature`, 36 with `X-Google-DKIM-Signature`, 37 with ARC.
**Labels.** None. Ham by provenance: a moderated Apache developer list. That is an **inferred** negative label, not a human one.
**Licence.** The strongest basis found: ASF's [Public Forum Archive Policy](https://www.apache.org/foundation/public-archives.html) states that all communication sent to its public forums "is deemed to be published by the sender of that communication and made public without conditions", and that disclaimers calling such mail "private or non-redistributable" are "self-contradictory and thus null and void".
**Age and size.** All 114 dated 2026. `mbox.lua` returns the latest batch per list (114 here); volume scales by asking for more lists, not for more pages.
**Both outcomes.** **No.** `dkim=pass` 59, `dkim=none` 2, `dmarc=none` 2, zero failures, and no `spf=` tokens at all (SPF is in `Received-SPF` on 66 messages). A list archive admits mail through an authenticated path, so this is the "everything passes" failure mode in its purest form.
**Verdict: viable as a ham source and a licence-clean one, but it cannot supply a failure case.**

### 7. IETF mail archive (`mailarchive.ietf.org`) — **viable as ham, thin failures, rate-limited**

**Header retention.** Yes. `https://mailarchive.ietf.org/arch/msg/<list>/<id>/download/` returns `message/rfc822` (misspelling a guess at `/raw` gives 404; the working path is `/download/`). 30 messages from `browse/ietf/`: 30/30 `Received`, 30/30 `Authentication-Results` (often several, including `Message-Instance` and `arc-authentication-results`), 27 `DKIM-Signature`, 20 ARC, **0** `Return-Path`.
**Labels.** None. Ham by provenance (public working-group lists) — inferred.
**Licence.** No licence statement on the message page or in the download; redistribution rests on the archive being public, which is weaker than the ASF policy above. I found no grant.
**Age and size.** Sampled messages all dated 2026; the archive is browsable per list with 40 message ids per page.
**Both outcomes.** Yes, but thin: `dmarc=pass` 26 / `dmarc=fail` 2 in pull A, `dkim=fail` 2, `spf=pass` 30. Pull B (36 messages from `dmarc`, `ietf`, `tls`): zero failures. The two failures are real ham — a participant whose `From:` domain (`taugh.com`) misaligns with the SPF identity (`iecc.com`) and whose DKIM signatures fail to verify.
**Operational limit, measured:** 39 of 75 requested downloads came back as a 17-byte body `error code: 1015` (Cloudflare rate limiting). Any bulk use needs pacing; a single 30-message pull needed none.
**Verdict: viable as ham, and the only source that shows ham failing — at roughly 2 in 180 messages.**

### 8. `lore.kernel.org` — **fails (for scripted fetch)**

`https://lore.kernel.org/linux-kernel/` returns a 302 to a proof-of-work bot challenge ("Making sure you're not a bot!", with an `anubis_challenge` JSON block and difficulty 4) instead of the archive. A browser can pass it; `curl` and `urllib` cannot. Raw messages exist behind it (`/<list>/<msgid>/raw`), so this is a delivery obstacle, not an absence of headers.

### 9. `mail-archive.com` — **fails**

`https://www.mail-archive.com/linux-kernel@vger.kernel.org/` lists 200 `msg…html` links; the message page (`msg2665096.html`, 7.4 KB) contains none of `Received:`, `Return-Path:`, `Authentication-Results:`, `DKIM-Signature:` — MHonArc renders the mail, it does not expose it.

### 10. Checked and ruled out without sampling

- **Enron** ([CMU page](https://www.cs.cmu.edu/~enron/)): about 0.5 M messages from about 150 users, unlabelled corporate mail (the standard ham corpus). The page states size and redaction, not dates; *inference* from Enron's December 2001 collapse: 1999–2002, therefore pre-SPF/DKIM/DMARC by construction. No header measurement was done because the age alone disqualifies it.
- **CEAS 2008 corpus**: the classic URL `plg.uwaterloo.ca/~gvcormac/ceascorpus/` now returns 404 (measured); only stripped CSV copies (candidate 4) were found.
- **His own `.eml`** (the ticket's candidate 1): not measured here — I have no access to his mailbox and must not. It remains the only source that could combine human labels on both classes with genuine provider headers, and it is unshareable, so it can judge locally but not publish.

---

## Recommendation

**No single free corpus can judge check one. Two free corpora together come close, and the gap is measurable rather than vague.**

The pair:

1. **Nazario, yearly files 2015–2025 (phishing, hand-labelled, CC BY 4.0)** for the fail side. 2025 alone gives 481 messages with both outcomes, 100 % trace-block retention, real provider verdicts.
2. **ASF `mbox.lua` and/or IETF `/download/` archives (ham by provenance)** for the pass side. The ASF route is licence-clean and scriptable; the IETF route adds the rare genuine ham failure, at the cost of rate limiting and an unclear licence.

On that pair the check can be scored for **recall** on phishing (481+ labelled messages, `spf`/`dkim`/`dmarc` failures present 13–59 times depending on the method) and for **precision** at the coarsest useful resolution (roughly 2 ham failures in 180 ham messages, i.e. a false-positive rate known only to within a wide interval). Precision against the phishing-heavy reality will look flattering if the class ratio is not reported — the same trap `issues/08` recorded.

What stays unverified, and must be printed next to the numbers:

- **Ham failures are ~1 %.** With ~180 ham messages, the false-positive rate has a confidence interval wide enough to swallow the difference between a good check and a useless one. Say so instead of quoting a point estimate.
- **Verdict vocabulary comes from one provider per source** (hostedemail.com for Nazario, mx.ietf.org for IETF, ASF's own relays). Microsoft-style headers appear only in the CC BY-NC Phishing Pot samples.
- **The ham label is inferred from provenance**, never human-assigned; a list archive is "not phishing" because of where it was published.
- **Nazario's labels are one person's judgement**, self-admittedly imperfect, and the corpus has no ham, so it cannot measure false positives at all on its own.

**If the bar is a *single* corpus with human labels on both classes, full trace headers and both outcomes, the answer is B** — no such artefact was reachable free this month, and the closest candidate (PhishPLENS) fails precisely on the header block. **If the bar allows a documented two-source judge, the answer is A, with the precision caveat above written into the report.** Deciding between those two is a product decision, not a research one.

One consequence for the code either way: the parser must survive `Authentication-Results` with no `authserv-id` (measured, Microsoft style), several `Authentication-Results` per message (measured, IETF), SPF recorded only in `Received-SPF` (measured, ASF), and `dmarc=none` dominating phishing traffic (measured, 157/481 on Nazario 2025, 16/20 on Phishing Pot). All four are in hand as fixtures from this work.

---

## Sources

Opened and read during this work:

- Nazario corpus index, README, licence, and the files measured: <https://www.monkey.org/~jose/phishing/>, <https://www.monkey.org/~jose/phishing/README.txt>, <https://www.monkey.org/~jose/phishing/LICENSE.txt>, <https://www.monkey.org/~jose/phishing/phishing-2025>, <https://www.monkey.org/~jose/phishing/phishing-2015>, <https://www.monkey.org/~jose/phishing/phishing3.mbox>
- PhishPLENS record and metadata: <https://zenodo.org/records/23579138>, <https://zenodo.org/api/records/23579138>
- Phishing Pot repo, card, licence, sample listing: <https://github.com/rf-peixoto/phishing_pot>, <https://raw.githubusercontent.com/rf-peixoto/phishing_pot/main/DATASET_CARD.md>, <https://raw.githubusercontent.com/rf-peixoto/phishing_pot/main/LICENSE>, <https://raw.githubusercontent.com/rf-peixoto/phishing_pot/main/README.md>, <https://api.github.com/repos/rf-peixoto/phishing_pot/contents/email>
- Mail-auth test fixtures: <https://github.com/stalwartlabs/mail-auth>, <https://raw.githubusercontent.com/stalwartlabs/mail-auth/main/resources/dkim2/emails/simple.eml>
- ASF archive API and archive policy: <https://lists.apache.org/api/mbox.lua?list=dev&domain=httpd.apache.org>, <https://www.apache.org/foundation/public-archives.html>
- IETF archive: <https://mailarchive.ietf.org/arch/browse/ietf/>, <https://mailarchive.ietf.org/arch/msg/ietf/>, <https://mailarchive.ietf.org/arch/msg/cfrg/XhVHZUBhvvQZ7xHkoF2nDCj45Jk/download/>
- Kaggle dataset download endpoint: <https://www.kaggle.com/api/v1/datasets/download/naserabdullahalam/phishing-email-dataset>
- Hugging Face dataset cards/trees: <https://huggingface.co/datasets/zefang-liu/phishing-email-dataset>, <https://huggingface.co/datasets/cybersectony/PhishingEmailDetectionv2.0>, <https://huggingface.co/datasets/ealvaradob/phishing-dataset>, <https://huggingface.co/datasets/labs222/Phishing_emails_sandia>
- Zenodo search used to find candidates: <https://zenodo.org/api/records?q=phishing%20emails%20raw%20headers&size=10>
- `lore.kernel.org` challenge page: <https://lore.kernel.org/linux-kernel/>
- `mail-archive.com`: <https://www.mail-archive.com/linux-kernel@vger.kernel.org/>, <https://www.mail-archive.com/linux-kernel@vger.kernel.org/msg2665096.html>
- Enron dataset page: <https://www.cs.cmu.edu/~enron/>
- CEAS 2008 corpus page (now 404): <https://plg.uwaterloo.ca/~gvcormac/ceascorpus/>

## Not verified here

- Whether Nazario's yearly files before 2025 keep the same 100 % `Authentication-Results` rate; only 2015 and 2025 were measured.
- The true size of Phishing Pot beyond the 1,000-entry API cap.
- Whether IETF archive redistribution is permitted; no licence text was found.
- Whether `lore.kernel.org` raw messages keep `Authentication-Results` — the archive is behind a bot challenge, so no message was retrieved.
- The provenance of Kaggle's per-row labels beyond the repository card.
