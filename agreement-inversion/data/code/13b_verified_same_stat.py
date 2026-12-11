#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 13, the same statistic as 96/691 in 07_contrast.py: release of the more accurate member on the cell, min_n=5, bootstrap question x model, B=2000 by default.
Subset of 106 questions remaining in the cleaned list of SimpleQA Verified. No model calls."""
import sys, os, csv as _csv
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
B = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
log = Log("13b_verified_same_stat.txt"); T = load_all()
vf = os.path.join(EXT, "simpleqa_verified", "simpleqa_verified.csv")
txt = {r["problem"].strip() for r in _csv.DictReader(open(vf, encoding="utf-8"))}
Q106 = load_q106()
KEEP = {i for i, q in Q106.items() if q["question"].strip() in txt}; assert len(KEEP) == 24
OUTS = set(HARD) - KEEP
eng = Engine(); groups = {}
gpt = lambda m: m.startswith("gpt-")
def add(name, wave, cond, ids0, min_n=5):
    M = T[wave]; ids = [i for i in sorted(set().union(*[set(d) for _, (l, d) in M.items()])) if i in ids0]
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 != l2 and cond(m1, m2):
            r = eng.add(wave, name, m1, l1, d1, m2, l2, d2, ids, min_n=min_n)
            if r is not None: groups.setdefault(name, []).append(r)
nog = lambda a, b_: not (gpt(a) or gpt(b_)); alls = lambda a, b_: True
add("august, without GPT, all 106", "aug-flag11", nog, set(HARD))
add("august, without GPT, 24 Verified", "aug-flag11", nog, KEEP)
add("august, without GPT, 82 outside Verified", "aug-flag11", nog, OUTS)
add("august, all pairs, 24 Verified", "aug-flag11", alls, KEEP)
add("july, all pairs, all 106", "july-mid", alls, set(HARD))
add("july, all pairs, 24 Verified", "july-mid", alls, KEEP)
eng.freeze(); C0 = eng.counts()
cm1 = [c["m1"] for c in eng.cells]; cm2 = [c["m2"] for c in eng.cells]
def stat(C, r, cw):
    w = cw[r]; k = (C["rok_o"][r] * w).sum(); o = (C["rres_o"][r] * w).sum(); ok = (C["rok"][r] * w).sum(); rr = (C["rres"][r] * w).sum(); op = (C["open"][r] * w).sum(); nn = (C["nall"][r] * w).sum()
    return k / o if o else np.nan, k, o, ok / rr if rr else np.nan, op / nn if nn else np.nan
one = np.ones(len(eng.cells)); rng = np.random.default_rng(SEED + 71); RR = {g_: [] for g_ in groups}
for b in range(B):
    wq = boot_q(eng, rng); wm = boot_m(rng); cw = np.array([wm[a] * wm[c] for a, c in zip(cm1, cm2)]); C = eng.counts(wq)
    for g_, r in groups.items():
        r = np.array(r)
        if cw[r].sum() == 0: continue
        RR[g_].append(stat(C, r, cw)[0])
rows = []
for g_, r in groups.items():
    p = stat(C0, np.array(r), one); ci = pct(RR[g_]); w_ = wilson(p[1], p[2])
    log(f"{g_} | pairs {len(r)} | coverage {p[4]:.3f} | {int(p[1])}/{int(p[2])} = {100*p[0]:.1f}% resampling [{100*ci[0]:.1f};{100*ci[1]:.1f}] Wilson [{100*w_[1]:.1f};{100*w_[2]:.1f}] | released accuracy. {p[3]:.3f}")
    rows.append(dict(group=g_, pairs=len(r), K=int(p[1]), N=int(p[2]), share=p[0], lo=ci[0], hi=ci[1], coverage=p[4], accuracy=p[3]))
write_csv("13_verified_same_statistic.csv", rows)
log("Done.")
