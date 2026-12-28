# Supplementary verification and reproducibility materials

Companion to *Verifiable AI Market Forecasting Using Bitcoin Timestamping and Prediction-Market Benchmarks*.

Data and verification cut-off: 27 December 2026. This bundle preserves the public inputs used for the reported reproduction and provides commands for repeating it. The materials are not a separate independent replication. The original study archive is fixed at:
https://github.com/vadimchernets/papers/tree/37e7ab90f9f27ac2799d734fb20b6e53a88cf2ae/sealed-before-the-open/data/analysis-release-2026-10-22

## Quick reproducibility checklist

From the extracted bundle's root, run the following commands. Python 3 (standard library) suffices for the tabular and chain checks. OpenSSL is required for the signatures; the OpenTimestamps Python package is required to parse detached Bitcoin proofs. Use a virtual environment if installing dependencies. On macOS use an independently trusted CA bundle (set CA_FILE in the signature command) and shasum -a 256 -c SHA256SUMS.txt if sha256sum is unavailable.

    sha256sum -c SHA256SUMS.txt
    python3 reproduce_chain.py
    python3 october/check_archive_inputs.py
    python3 october/portfolio/arena-code-tools-replay.py.txt october/portfolio
    python3 december/reproduce.py
    python3 december/check_coverage.py
    sh october/verify_timestamps.sh
    python3 -m pip install opentimestamps==0.5.0
    python3 anchors/verify_anchors.py

These are offline checks except for installation and independently obtaining trust roots or validating the Bitcoin chain. Use a locally validated Bitcoin node and the OpenTimestamps client for independent consensus validation. All verification scripts were exercised; the remaining limits are described below. The SHA256SUMS file is a transport check and does not itself establish the age or accuracy of data. The external commitments supply the time evidence.

## October 20/21: exact archive, not the live redacted book

From the `october` folder, download the fixed original book:
```sh
curl -fL 'https://raw.githubusercontent.com/vadimchernets/papers/37e7ab90f9f27ac2799d734fb20b6e53a88cf2ae/sealed-before-the-open/data/analysis-release-2026-10-22/council-book.jsonl' -o council-book.jsonl
head -n 159 council-book.jsonl | shasum -a 256
head -n 222 council-book.jsonl | shasum -a 256
head -n 224 council-book.jsonl | shasum -a 256
```
Expected:
- 159: 59673b9e21ac6d358e7dc3b811dc3d78f5286390094f7133e3704f57cac1a7d9
- 222: a9359a7741ef5f7aad7436e022a60813e2fc2f9ce76e130abe21dc820e59bd8c
- 224: dc2d5fb033a4fadf95e115cd8af62aa843e199a69d4bb0ec41508e79cf9f64f0

All 252 archived records' content seals, links, numbering and predecessor pointers recomputed correctly on 27 December.

The October 20 .ots file commits to the manifest with SHA-256 5c7d3a357f3cd8b9c27aa4c5d1e9e4750d522bd90b58ffe5193fc61356079d0f. The OpenTimestamps proof operations were parsed and matched the Merkle root of Bitcoin block 972334 (header 2026-10-20 13:55:20 UTC) via Blockstream's public API. The median time of the preceding 11 blocks is 12:45:08 UTC (the previous block's MTP); the current block's MTP is 12:45:12 UTC.
https://blockstream.info/block/00000000000000000001ad1d41e71f2960ef80679ae029652926206e470f8493

### Recovered RFC 3161 tokens
These five original binary timestamps were retrieved from Internet Archive captures of the old public operator host, not created retrospectively. The manifests are byte-identical to those in the fixed GitHub archive. URLs:
- https://web.archive.org/web/20261021143340id_/https://trends.polyhelper.ai/markets/proof/2026-10-21/130019Z.txt.freetsa.tsr
- https://web.archive.org/web/20261021153730id_/https://trends.polyhelper.ai/markets/proof/2026-10-21/130019Z.txt.digicert.tsr
- https://web.archive.org/web/20261021153730id_/https://trends.polyhelper.ai/markets/proof/2026-10-21/132337Z.txt.freetsa.tsr
- https://web.archive.org/web/20261021143340id_/https://trends.polyhelper.ai/markets/proof/2026-10-21/132337Z.txt.digicert.tsr
- https://web.archive.org/web/20261021143340id_/https://trends.polyhelper.ai/markets/proof/2026-10-21/132337Z.txt.sectigo.tsr
- https://web.archive.org/web/20261021143340id_/https://trends.polyhelper.ai/markets/proof/2026-10-21/tsa/freetsa-tsa.crt
- FreeTSA root obtained independently: https://freetsa.org/files/cacert.pem; its SHA-256 fingerprint matched the Wayback copy exactly.

Verify from `october/` with OpenSSL:
```sh
for stamp in 130019Z 132337Z; do
  openssl ts -verify -data "$stamp.txt" -in "$stamp.txt.freetsa.tsr" \
    -CAfile tsa/freetsa-cacert.pem -untrusted tsa/freetsa-tsa.crt
  openssl ts -verify -data "$stamp.txt" -in "$stamp.txt.digicert.tsr" -CApath /etc/ssl/certs
done
openssl ts -verify -data 132337Z.txt -in 132337Z.txt.sectigo.tsr -CApath /etc/ssl/certs
```
The system CA path varies by OS. Verify the roots independently. FreeTSA certificate passed verification using the independently downloaded root (OpenSSL notes that the signer is not a CA certificate, as expected). All five checks returned Verification: OK. The included verify_timestamps.sh also changes one byte of the first manifest in a temporary file; the original token rejects that altered manifest. Use `openssl ts -reply -in FILE.tsr -text` to inspect the signed genTime. FreeTSA and DigiCert give 13:00:19 UTC for 130019Z; FreeTSA, DigiCert and Sectigo give 13:23:37 UTC for 132337Z. All five specify no separate accuracy field. The claims rely on the trusted authorities' recorded genTime, not a mathematical guarantee of exact real time.

## December: verified snapshot distinct from original October file

Pinned source: https://github.com/vadimchernets/ai-vs-market/tree/29b55bf7e051d5dcf373b8612927fc170b7fe6b9
The original published OTS receipt for the 2,950-record snapshot contained pending attestations only. On 27 December, upgrading a local copy succeeded; the upgraded detached proof retains the same manifest digest and contains four Bitcoin block attestations (981746, 981749, 981764, 981784). Each calculated Merkle root matched the public Blockstream API. Block 981746 has header time 2026-12-26 22:34:42 UTC.
The upgraded .ots is supplied alongside the original .ots. Save a copy named exactly like the manifest plus ".ots" before running ots verify with an independent Bitcoin node.
Manifest SHA-256: 6330ad77c70de3f7c9d1cc1248af5a5e9bb7cd54336430395a8dea4d2c4a3987
Public live book downloaded 27 December: 2950 records, SHA-256 303a8b387a00467396647f47e958e97d8863f8761476c2317d5e7b1a6f89ada4, matching the manifest. This is the current redacted snapshot, not the unaltered historical October book. It commits to the December snapshot at anchoring time; it does not independently prove pre-open existence of every constituent forecast.

## Important distinction
The historical byte-level verification must use the fixed original archive. The public live copy of the book omits certain third-party market data, and the new GitHub mirror also replaces some journal lines with digest-only records. The original October prefix hashes do not match these copies; their claimed predecessor links alone do not reconstruct redacted payloads.

## Extended reproducibility materials

The October public archive's 252-line council-book.jsonl and asks.jsonl are included verbatim, alongside the recovered original proof files. The declared rule's one-line asks prefix is committed by 041639Z.txt and its included original .ots receipt. (The first line's SHA-256 is 4fe8cf77ec8640f4c69c92ceddaf41ca419bb1aa2db3811438e7ae219cfd2a20.)

The December directory contains the exact redacted public journal downloaded from the operator's public API on 27 December, not the digest-only GitHub mirror. Run the Python 3 scripts with the standard library only:

    python3 reproduce_chain.py
    python3 december/reproduce.py

The first reproduces the historical prefixes and counts the December payload mismatches (474, including 472 flagged redactions and two unflagged poly_rows_rule rows). The second checks the December file SHA-256, calculates the 133-question matched-Polymarket comparison and recreates the matched-questions.csv. The mean probabilities are obtained from paired individual-seat AI and market values (not the stored consensus). The script selects the latest crowd entry for each session; no thin-volume filter is imposed. The Brier means are 0.21327887259623138 and 0.1854760985839102, and the pooled difference is 0.02780277401232118. Its moving block bootstrap uses 45 ordered represented sessions, contiguous blocks of five, 10000 draws, replacement, truncated to 45 sessions, and Python Random seed 20261227. The empirical percentile endpoints are the sorted draws at zero-based indices 249 and 9749: 0.010592809253048568 and 0.04430381356142386. The stored scoreboard's Council average is 0.213791; the difference remains unreconciled. The comparison is exploratory, not a registered F12/F13 test.

The raw December snapshot was already redacted by its publisher. Verify its raw bytes against the external commitments rather than trusting this copy alone. The two unflagged mismatches are rule records, not forecast answers; the original withheld payloads are not supplied.


## Archival replay, coverage and other checks

- october/portfolio/ preserves the three public input files and the original archived replay script. Their hashes match the pinned October release's manifest.csv, copied as october/archive-manifest.csv. The script reproduces 420 rows, 167 accounts and 1,142 trades across 19–21 October: 336 cent-exact, 84 within rounding tolerance, zero outside it; maximum absolute value difference $0.0445. The current replay is not the earlier reported 253-row replay. The archived council-forecasts.csv has 3,792 data rows. The earlier 9,318-value Brier replay is a result reported by the original study, not a new replay here.
- december/check_coverage.py reproduces 47/48 scored sessions, the published scoreboard values, 14 late answer records on 17 December (12 distinct seat identifiers, including two repeated seats), and 53 public candidate Polymarket rows from session 11 with recorded volume >= $1,000. The last count uses the latest public crowd row per session, not authenticated run-line sealed volume, and Kalshi contract information is unavailable; F12/F13 remain unresolved if fewer than 100 eligible market-sessions are available.
- anchors/blockstream-headers.json contains explorer responses, including the raw 80-byte headers and block IDs, retrieved on 27 December from https://blockstream.info/api/block-height/{height}, /block/{id}, and /block/{id}/header. anchors/verify_anchors.py verifies the exact manifest digest in each detached receipt, matches the computed Merkle root, confirms each supplied header hash and its individual proof-of-work, and computes the median of the preceding eleven headers for 972334. The four October and four December named block heights can be rechecked without querying a live explorer. The limited header set does not independently prove membership in the best Bitcoin chain; validate using a full node for that stronger claim.
- sources/osf-registration.json is the response from https://api.osf.io/v2/registrations/9q86n/ and records date_registered = 2026-10-22T05:50:36.445657. sources/rekor-3368351276.json and sources/rekor-3368763032.json preserve the explorer API responses for the two discussed transparency-log entries. They are not independent Rekor inclusion verification.
- The NeuPortal dataset card and API metadata are preserved from https://huggingface.co/datasets/neuportal/neuportal-forecast-ledger/raw/main/README.md and https://huggingface.co/api/datasets/neuportal/neuportal-forecast-ledger. The 10 November revision (cd4b69340850825773f017c4d47ab6c54a772151) reports 5,654 resolved calls sealed before outcome; model/market Brier 0.196/0.160. The Zenodo concept DOI resolves to version 24051885, an earlier November release; the cited scores come from the pinned Hugging Face revision, not that earlier release. Latest related Internet-Draft as of 27 December: https://www.ietf.org/archive/id/draft-fassbender-scitt-time-anchor-09.html (document dated 21 December; work in progress).

Original data and code remain subject to their respective source licences and terms; the supplementary files do not supply withheld third-party market data.
