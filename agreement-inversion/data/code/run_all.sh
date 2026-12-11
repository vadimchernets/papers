#!/bin/sh
# Full recomputation from the shipped responses and the downloaded third-party data. No model calls.
# Usage: sh run_all.sh [python-executable]    (default: python3)
# Runtime: roughly 30-60 minutes on one core. Results go to ../results/{tables,logs,figures}.
cd "$(dirname "$0")" || exit 1
PY=${1:-python3}
$PY --version
$PY fetch_external_data.py || exit 1
for s in "01_formula_oos.py 2000" "02_regime_map.py 2000" "03_same_lab.py 5000" "04_self_agreement.py 5000" "05_tost.py 5000" "07_contrast.py 3000" "08_d48_android.py 5000" "09_r9_goel.py 3000" "11_channel_grader.py" "06_echo.py" "10_reconcile.py" "12_second_lab_variants.py" "13_simpleqa_verified.py" "13b_verified_same_stat.py 2000" "14_helm_natural_qa.py 2000" "15_livebench.py 1000" "16_marginal_null.py 40" "17_kim_table7.py 2000" "18_tier_pooled.py 2000" "figs.py" "figs_final.py"; do
  echo "== $s"; $PY $s > /dev/null || echo "ERROR in $s"
done
echo done
