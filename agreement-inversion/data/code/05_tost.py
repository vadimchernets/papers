#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 5. Equivalence test: pair versus best single (releasable) on familiar questions. Margin ±2 pp declared in advance.
Delta_rel = PPV - accuracy of the same model on all resolved eligible questions. Cluster: question, B=5000. p: null-centred resampling, TOST = larger; Holm over the 'familiar' family."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
MARGIN = 0.02
log = Log("05_tost.txt"); T = load_all()
eng = Engine(); meta = []
def add(w, a, b_, label, fam, f=lambda i: True):
    M = T[w]; la, da = M[a]; lb, db = M[b_]
    eng.add(w, label, a, la, da, b_, lb, db, [i for i in sorted(set(da) | set(db)) if f(i)], released=a); meta.append((w, a, b_, label, fam))
nh = lambda i: i not in HARD; hh = lambda i: i in HARD
for a, b_ in (("gpt-5.6-sol", "claude-fable-5"),):
    add("aug-flag", a, b_, "SimpleQA without 106", "familiar", nh); add("aug-flag", a, b_, "h106", "familiar", hh); add("aug-fresh", a, b_, "fresh (GPT via API)", "contrast")
for a in ("gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol"):
    for b_ in ("claude-opus-5-5", "claude-fable-5-1"):
        add("oct-strat", a, b_, "strat", "familiar"); add("oct-hard106", a, b_, "h106", "familiar"); add("oct-fresh", a, b_, "fresh", "contrast")
# pairs without arms that may search: the more accurate one is released, august
for a, b_ in (("claude-fable-5", "gemini-3.1-pro"), ("claude-fable-5", "grok-4.5"), ("gemini-3.1-pro", "grok-4.5"), ("claude-fable-5", "deepseek-v4-pro")):
    add("aug-flag11", a, b_, "SimpleQA without 106", "familiar, no search", nh)
    add("aug-flag11", a, b_, "h106", "familiar, no search", hh)
eng.freeze(); C0 = eng.counts(); N = len(meta)
rng = np.random.default_rng(SEED + 50); D = np.zeros((B, N))
for b in range(B):
    C = eng.counts(boot_q(eng, rng))
    with np.errstate(invalid="ignore", divide="ignore"): D[b] = C["rok_o"] / C["rres_o"] - C["rok"] / C["rres"]
pt = C0["rok_o"] / C0["rres_o"] - C0["rok"] / C0["rres"]
rows = []
for j, (w, a, b_, lab, fam) in enumerate(meta):
    d = D[:, j]; d = d[np.isfinite(d)]; dc = d - pt[j]
    pL = float(np.mean(dc >= pt[j] + MARGIN)); pU = float(np.mean(dc <= pt[j] - MARGIN)); pT = max(pL, pU)
    c90 = pct(d, 5, 95); c95 = pct(d)
    dec = "equivalence established" if (c90[0] > -MARGIN and c90[1] < MARGIN) else ("distinct (interval beyond margin)" if (c95[0] > MARGIN or c95[1] < -MARGIN) else "not established" + (" (below zero)" if c95[1] < 0 else " (above zero)" if c95[0] > 0 else ""))
    rows.append(dict(family=fam, wave=w, released=a, partner=b_, set=lab, K=int(C0["rok_o"][j]), O=int(C0["rres_o"][j]), solo_K=int(C0["rok"][j]), solo_N=int(C0["rres"][j]), ppv=C0["rok_o"][j] / C0["rres_o"][j], solo=C0["rok"][j] / C0["rres"][j], d_rel=float(pt[j]), lo90=c90[0], hi90=c90[1], lo95=c95[0], hi95=c95[1], p_tost=pT, decision=dec))
for fam in sorted(set(m[4] for m in meta)):
    ix = [k for k, r in enumerate(rows) if r["family"] == fam]
    order = sorted(ix, key=lambda k: rows[k]["p_tost"]); run = 0
    for rank, k in enumerate(order):
        run = max(run, min(1.0, rows[k]["p_tost"] * (len(order) - rank))); rows[k]["p_holm"] = run
for fam in ("familiar", "familiar, no search", "contrast"):
    log(f"\n== {fam} ==")
    for r in rows:
        if r["family"] != fam: continue
        log(f"{r['wave']} {r['released']}+{r['partner']} | {r['set']} | PPV {r['K']}/{r['O']}={r['ppv']:.3f} | solo {r['solo_K']}/{r['solo_N']}={r['solo']:.3f} | Δ {r['d_rel']:+.3f} 90%[{r['lo90']:+.3f};{r['hi90']:+.3f}] 95%[{r['lo95']:+.3f};{r['hi95']:+.3f}] | pTOST {r['p_tost']:.3f} Holm {r['p_holm']:.3f} | {r['decision']}")
write_csv("05_tost.csv", rows)
log("\nDone.")
