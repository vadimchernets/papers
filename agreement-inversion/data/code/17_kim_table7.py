#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""External check: A. Kim et al. 2025 (repository llm_correlated_errors_public, data/helm/: MMLU, multiple choice, per-pair aggregates; no per-item answers). Observed PPV = both_correct_rate / overall_agreement_rate. Constants are frozen. Interval over models only.
b. SimpleQA Verified, table 7 (arXiv 2509.07968): 13 models, accuracies only; no agreement outcomes, so these are predictions, not a check."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
B = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
log = Log("17_kim_table7.txt"); DD = os.path.join(EXT, "kim")
C_ = pd.read_csv(DD + "/model_correlations.csv"); A_ = pd.read_csv(DD + "/model_accuracy.csv"); O_ = pd.read_csv(DD + "/model_overview.csv")
A_["model_accuracy"] = pd.to_numeric(A_["model_accuracy"], errors="coerce"); A_ = A_.dropna(subset=["model_accuracy"]); acc = dict(zip(A_["model"], A_["model_accuracy"])); co = dict(zip(O_["model string"], O_["company"]))
C_ = C_[C_.model1.isin(acc) & C_.model2.isin(acc)].copy()
log(f"pairs in total {len(C_)}, models {len(set(C_.model1)|set(C_.model2))}, companies {len(set(co.get(m) for m in acc))}")
C_["cross"] = [co.get(a) != co.get(b_) for a, b_ in zip(C_.model1, C_.model2)]
for k_ in ("both_correct_rate", "overall_agreement_rate", "agreement_rate_when_both_wrong"): C_[k_] = pd.to_numeric(C_[k_], errors="coerce")
C_ = C_.dropna(subset=["both_correct_rate", "overall_agreement_rate"]); X = C_[C_.cross].copy(); X["a1"] = X.model1.map(acc); X["a2"] = X.model2.map(acc)
X["ppv"] = X.both_correct_rate / X.overall_agreement_rate
a1, a2 = X.a1.values, X.a2.values; f = np.zeros(len(X), bool); obs = X.ppv.values
pf = predict(FROZEN, a1, a2, f)["ppv"]; pi = predict(FROZEN, a1, a2, f, mode="indep")["ppv"]; pb = np.maximum(a1, a2)
mods = sorted(set(X.model1) | set(X.model2)); mx = {m: k for k, m in enumerate(mods)}; i1 = X.model1.map(mx).values; i2 = X.model2.map(mx).values
def m(w):
    wm = lambda e: float((np.nan_to_num(e) * w).sum() / w.sum()); return wm(np.abs(pf - obs)), wm(np.abs(pi - obs)), wm(np.abs(pb - obs)), wm(pf - obs)
p0 = m(np.ones(len(X))); rng = np.random.default_rng(SEED + 170); R_ = []
for b in range(B):
    wm_ = rng.multinomial(len(mods), np.ones(len(mods)) / len(mods)).astype(float); w = wm_[i1] * wm_[i2]
    if w.sum() == 0: continue
    v = m(w); R_.append((v[0], v[0] - v[1], v[0] - v[2]))
R_ = np.array(R_); c = [pct(R_[:, k]) for k in range(3)]
log(f"a. MMLU, pairs of different companies {len(X)}: MAE formula {p0[0]:.3f} [{c[0][0]:.3f};{c[0][1]:.3f}] | independent {p0[1]:.3f} | best {p0[2]:.3f} | vs indep. {p0[0]-p0[1]:+.3f} [{c[1][0]:+.3f};{c[1][1]:+.3f}] | vs best {p0[0]-p0[2]:+.3f} [{c[2][0]:+.3f};{c[2][1]:+.3f}] | formula shift {p0[3]:+.3f}")
log(f"   observed PPV: min {obs.min():.3f}, median {np.median(obs):.3f}, max {obs.max():.3f}; model accuracy {min(acc.values()):.3f} ... {max(acc.values()):.3f}; F/W (agreement_rate_when_both_wrong) median {X.agreement_rate_when_both_wrong.median():.3f}")
from scipy.stats import spearmanr
g = np.sqrt(a1 * a2); log(f"   Spearman(g, PPV) {spearmanr(g, obs).correlation:+.3f}; gap PPV minus best: median {np.median(obs-pb):+.3f}; share of pairs with PPV < the_best {np.mean(obs<pb):.3f}")
kg = lgs(FROZEN["k0"] + FROZEN["k1"] * g); log(f"   kappa(g) of the formula, median {np.median(kg):.3f} versus observed F/W {X.agreement_rate_when_both_wrong.median():.3f}")
same = C_[~C_.cross]; xx = C_.copy(); 
log(f"   F/W median: different companies {X.agreement_rate_when_both_wrong.median():.3f}, same company {same.agreement_rate_when_both_wrong.median():.3f} (pairs {len(same)})")
T7 = {"Gemini 2.5 Pro": (.553, "google"), "GPT 5": (.509, "openai"), "o3": (.516, "openai"), "GPT 4.1": (.398, "openai"), "GPT 4o": (.344, "openai"), "DeepSeek R1 (0528)": (.327, "deepseek"), "Claude Opus 4": (.192, "anthropic"), "Gemini 2.5 Flash": (.278, "google"), "GPT 5 Mini": (.173, "openai"), "o4-mini": (.230, "openai"), "Claude Sonnet 4": (.125, "anthropic"), "GPT 5 Nano": (.102, "openai"), "Gemini 2.5 Flash Lite": (.102, "google")}
rows = []
for (m1, (x1, l1)), (m2, (x2, l2)) in itertools.combinations(T7.items(), 2):
    if l1 == l2: continue
    r = predict(FROZEN, np.array([x1]), np.array([x2]), np.array([False])); rows.append(dict(m1=m1, m2=m2, a1=x1, a2=x2, ppv=float(r["ppv"][0]), cov=float(r["cov"][0])))
write_csv("17_verified_table7_predictions.csv", rows); pv = [r["ppv"] for r in rows]
log(f"B. Table 7 Verified: pairs of different labs {len(rows)}; predicted PPV from {min(pv):.3f} to {max(pv):.3f}; at accuracy 55.3% and 50.9% (Gemini 2.5 Pro + GPT 5) {[r['ppv'] for r in rows if r['m1']=='Gemini 2.5 Pro' and r['m2']=='GPT 5'][0]:.3f}, coverage {[r['cov'] for r in rows if r['m1']=='Gemini 2.5 Pro' and r['m2']=='GPT 5'][0]:.3f}. The table has no agreement outcomes, this is not a check.")
log("Done.")
