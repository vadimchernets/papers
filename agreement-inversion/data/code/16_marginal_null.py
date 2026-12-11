#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Permutation null of shared wrong answers per Ding (arXiv 2607.08065, table 8): among questions where both erred, the share of identical wrong answers versus a permutation of one model's wrong answers over these questions (the wrong-answer marginal is preserved). Open answers: agreement by the same engine. Pool over pairs of different labs."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
Bp = int(sys.argv[1]) if len(sys.argv) > 1 else 40
CAP = 150  # per permutation, at most CAP pair positions are counted: the null-mean estimate is unbiased, the tail p rough
log = Log("16_marginal_null.txt"); T = load_all()
gpt = lambda m: m.startswith("gpt-")
def run(name, wave, cond, ids=None):
    M = T[wave]; rng = np.random.default_rng(SEED + 160); obs = tot = 0; nul = np.zeros(Bp); np_ = 0
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 == l2 or not cond(m1, m2): continue
        I = [i for i in sorted(set(d1) & set(d2)) if (ids is None or i in ids) and d1[i][1] is False and d2[i][1] is False and not d1[i][2] and not d2[i][2]]
        if len(I) < 5: continue
        np_ += 1; x = [d1[i][0] for i in I]; y = [d2[i][0] for i in I]
        obs += sum(equiv(a, c) is True for a, c in zip(x, y)); tot += len(I)
        scale = len(I) / min(len(I), CAP)
        for b in range(Bp):
            pm = rng.permutation(len(I)); nul[b] += scale * sum(equiv(x[k], y[pm[k]]) is True for k in range(min(len(I), CAP)))
    p = (1 + (nul >= obs).sum()) / (Bp + 1)
    log(f"{name} | pairs {np_} | both wrong, not refusal {tot} | matched {obs}/{tot} = {100*obs/tot:.1f}% | null mean {100*nul.mean()/tot:.1f}%, 95-th percentile {100*np.percentile(nul,95)/tot:.1f}% | ratio {obs/max(nul.mean(),1e-9):.1f} | permutations {Bp}")
nog = lambda a, b_: not (gpt(a) or gpt(b_)); alls = lambda a, b_: True
run("july, all pairs, whole SimpleQA", "july-mid", alls)
run("july, all pairs, 106", "july-mid", alls, HARD)
run("august, without GPT, whole SimpleQA", "aug-flag11", nog)
run("august, without GPT, 106", "aug-flag11", nog, HARD)
run("august, all pairs, whole SimpleQA", "aug-flag11", alls)
run("august, fresh", "aug-fresh", alls)
run("october, fresh", "oct-fresh", alls)
log("Done.")
