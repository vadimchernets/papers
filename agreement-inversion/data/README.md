> Data and code for *Agreement Inversion Is Not a Mid-Tier Property: Precision of Agreed LLM Answers Follows Pair Accuracy* ([SSRN 7682960](https://ssrn.com/abstract=7682960); full text in the [folder above](../)). This is the package that was deposited on Zenodo as 10.5281/zenodo.24090584 (9 November 2026) until December 2026; it now lives here. Licence as there: CC BY 4.0.

# Supplementary material: code and data

This package reproduces every number, table and figure computed from data in the paper. It contains

* `data/responses/`: our collected model responses (one JSON object per call: question index `orig_idx`, model, reference answer `gold`, model answer, stated confidence, channel, and for graded files the grade). 64 files covering the July wave (`frontier_graded.jsonl`, `local_simpleqa_graded.jsonl`), the August wave (`august_arm_*`), the variance arm (`variance_arm_*`), the fresh-question set (`fresh_set_*`), the product-fact arm (`product_*`) and the October collection (`refresh_2026-10_*`). Question texts are not included; questions are identified by their row index in the public SimpleQA test set.
* `data/metadata/`: `variance_subsample_100.json` (the 100 sampled question indices), `hard106_idx.json` (indices of the 106 questions of Section 5.1), `certification_model_params.json` (frozen constants of the certification model), `helm_models.txt` (HELM runs used, with the Lite release version of each).
* `code/`: analysis scripts, grading engine, figure scripts.
* No third-party dataset is redistributed. `code/fetch_external_data.py` downloads them (SimpleQA test set, SimpleQA Verified, the model-pair tables of Kim et al. 2025, HELM Lite NaturalQuestions closed-book runs, LiveBench) from their public sources into `data/external/` (about 150 MB). Please respect the licenses stated at those sources.

No script calls any model or API. Re-running needs only the files above.

## Requirements

Python 3.9 or newer; `numpy==1.26.4`, `scipy==1.13.1`, `matplotlib==3.9.4`, `pandas==2.3.3`, `pyarrow==21.0.0` (see `requirements.txt`; the reference run used Python 3.9.6). Random seeds are fixed inside the scripts.

## Running

    cd code
    sh run_all.sh python3          # downloads external data, then runs all scripts (30-60 minutes on one core)

or a single script, for example `python3 03_same_lab.py 5000` (the optional argument is the number of bootstrap resamples; `run_all.sh` lists the values used). Outputs: `results/tables/*.csv`, `results/logs/*.txt` (the printed result lines), `results/figures/*.png`, `results/figs_final_values.json` (numbers drawn on the final figures). Scripts 13 to 17 need the downloaded data; scripts 01 to 12 and 18 do not.

## Which script produces what

| Script | Content (paper section) | Main outputs |
|---|---|---|
| `01_formula_oos.py` | Certification formula out of sample: leave-one-lab-out, leave-one-model-out, wave splits, held-out sets, product facts | `01_*` tables and log |
| `02_regime_map.py` | Regime map: tier x difficulty x set, coverage, accuracy of agreed answers, lift over best single | `02_*` |
| `03_same_lab.py` | Same-lab versus different-lab pairs, equal-coverage comparison | `03_*` |
| `04_self_agreement.py` | Self-agreement of one model versus two labs (variance arm) | `04_*` |
| `05_tost.py` | Equivalence test (TOST) of pair precision against the released model | `05_*` |
| `06_echo.py` | Verbatim-echo index and the SimpleQA-versus-fresh gap | `06_*` |
| `07_contrast.py` | Failure on the 106 questions: mid-tier models versus flagships, leave-panel-out | `07_*` |
| `08_d48_android.py` | Which GPT release is needed; second pair with intervals | `08_*` |
| `09_r9_goel.py` | Comparison with the error-overlap quantities of Goel et al. (2025) | `09_*` |
| `10_reconcile.py` | Recomputation of counts quoted in earlier reports | `10_reconcile.csv` |
| `11_channel_grader.py` | Same questions through the client and the direct API; grader sensitivity | `11_*` |
| `12_second_lab_variants.py` | Second lab without GPT; self-agreement without GPT | `12_*` |
| `13_simpleqa_verified.py`, `13b_verified_same_stat.py` | Robustness to reference answers: the 106 questions inside SimpleQA Verified | `13_*` |
| `14_helm_natural_qa.py` | External check on HELM NaturalQuestions (closed book) | `14_*` |
| `15_livebench.py` | External check on LiveBench | `15_*` |
| `16_marginal_null.py` | Permutation null of shared wrong answers | log |
| `17_kim_table7.py` | Predictions of the formula for Kim et al. pair tables | `17_*` |
| `18_tier_pooled.py` | Tier at equal accuracy, pooled | `18_*` |
| `figs.py` | Figures 1, 2, 3, 4, 5, 6, 7 from the tables | `results/figures/fig*.png` |
| `figs_final.py` | Final figures A to F from the tables and logs | `results/figures/fig[A-F].png` |

Shared code: `common.py` (loading, pair counting, bootstrap, the certification model), `cf_engine.py` (deterministic answer-equivalence and grading engine, file lists).

## Notes

* Reference answers (`gold`) appear only as short strings attached to each response record; the question texts and the full third-party datasets are fetched from the original sources.
* Differences in the last digit can occur across numpy/scipy versions in bootstrap intervals; point counts (k/n) are exact.
