# Analysis release of 22 October 2026

The immutable analysis release that *Sealed Before the Open: A Verifiable Standard for Measuring AI Forecasts of Financial Markets* ([SSRN 7653679](https://ssrn.com/abstract=7653679); full text in the [folder above](../)) reads: the book, the forecasts, the statistics, the protocol, the code files, the files of the recount, the published questions and every stamped list with its `.ots` proof.

Folder: [`analysis-release-2026-10-22/`](analysis-release-2026-10-22/). Every file is listed in `manifest.csv` with its SHA-256, size and retrieval time (UTC); check with `cd analysis-release-2026-10-22 && tail -n +2 manifest.csv | awk -F, '{print $2"  "$1}' | shasum -a 256 -c`.

This is the release that was deposited on Zenodo as record no. 23552700 (created 2026-10-22 05:51Z) until December 2026; it now lives here, file for file. Licence as there: data CC BY 4.0, attribution "AI Council · Markets, https://polyhelper.ai/trends/markets/".

# Verification supplement of 27 December 2026

Folder: [`verification-supplement-2026-12-27/`](verification-supplement-2026-12-27/). One archive, [`JBBA_Reproducibility_Supplement_2026-12-27_Complete.zip`](verification-supplement-2026-12-27/JBBA_Reproducibility_Supplement_2026-12-27_Complete.zip) (SHA-256 `f230ae00f1134e7a230520e0d7555022f6a022894377a19dcf9bea78d4d3a7ae`), with everything needed to repeat the checks offline: the October book and forecasts, the five original RFC 3161 time-stamp tokens of 21 October recovered from the Internet Archive, the Bitcoin receipts and block headers, the public December book with its upgraded receipt, the 133 matched prediction-market questions, and the scripts that recompute them. Start with its [README](verification-supplement-2026-12-27/README.md); [`SHA256SUMS.txt`](verification-supplement-2026-12-27/SHA256SUMS.txt) lists every file inside.

On macOS, run the signature check with `CA_FILE=/etc/ssl/cert.pem sh october/verify_timestamps.sh`.
