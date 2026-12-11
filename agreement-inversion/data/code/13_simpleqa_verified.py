#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Robustness to gold answers: the failure on 106 on the questions remaining in the cleaned list of SimpleQA Verified (arXiv 2509.07968). No model calls."""
import sys, os, json, csv as _csv
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
log = Log("13_simpleqa_verified.txt"); T = load_all()
V = {}
for r in _csv.DictReader(open(os.path.join(EXT, "simpleqa_verified", "simpleqa_verified.csv"), encoding="utf-8")):
    V[int(r["original_index"])] = r
Q106 = load_q106()
idx_ok = sum(1 for i, q in Q106.items() if i in V and V[i]["problem"].strip() == q["question"].strip())
idx_in = sum(1 for i in Q106 if i in V)
txt = {r["problem"].strip(): i for i, r in V.items()}
by_text = {i for i, q in Q106.items() if q["question"].strip() in txt}
log(f"In Verified questions in total {len(V)}. Of our 106: by index {idx_in}, index and text matched {idx_ok}, by text {len(by_text)}")
keep = by_text
same_gold = sum(1 for i in keep if V[txt[Q106[i]['question'].strip()]]["answer"].strip().lower() == Q106[i]["gold"].strip().lower())
log(f"Of the remaining, the gold answer matched verbatim: {same_gold}/{len(keep)}")
for i in sorted(keep):
    a = V[txt[Q106[i]['question'].strip()]]["answer"].strip()
    if a.lower() != Q106[i]["gold"].strip().lower(): log(f"  different gold {i}: our {Q106[i]['gold']!r} / Verified {a!r}")
def pool(wave, cond, ids):
    M = T[wave]; k = n = 0
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 == l2 or not cond(m1, m2): continue
        for i in ids:
            x, y = d1.get(i), d2.get(i)
            if x is None or y is None: continue
            if open_gate(x[0], x[2], y[0], y[2]):
                for z in (x, y):
                    if z[1] is not None: n += 1; k += bool(z[1])
    return k, n
gpt = lambda m: m.startswith("gpt-")
for nm, w, c in (("august, without GPT", "aug-flag11", lambda a, b: not (gpt(a) or gpt(b))), ("august, all pairs", "aug-flag11", lambda a, b: True), ("july, all pairs", "july-mid", lambda a, b: True)):
    k0, n0 = pool(w, c, sorted(HARD)); k1, n1 = pool(w, c, sorted(keep)); k2, n2 = pool(w, c, sorted(HARD - keep))
    log(f"{nm}: all 106 {k0}/{n0}={100*k0/max(n0,1):.1f}% | in Verified {k1}/{n1}={100*k1/max(n1,1):.1f}% | outside Verified {k2}/{n2}={100*k2/max(n2,1):.1f}%")
