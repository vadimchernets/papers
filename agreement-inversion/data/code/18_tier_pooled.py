#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 18. No model calls, only the collected files.
A. Tier at equal accuracy over all five quintiles of its own tier: residual (observed minus predicted by the frozen
   model accuracy of the agreeing answers, using the cell's own accuracies), weighted by the number of agreeing; difference august without GPT minus july,
   bootstrap question x model. The model does not know the tier, so the difference of residuals = the tier's contribution beyond the pair's accuracies.
B. Same, and the hardest quintile without kimi-k3 in both tiers (kimi-k3 is in both the july and the august set).
C. Lift (lift: accuracy of the released answer with the gate open / closed) with an interval on 106 and in the hardest quintile.
Definitions of cells and quintiles as in 07_contrast.py, part C."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
log = Log("18_tier_pooled.txt"); T = load_all()
eng = Engine(); groups = {}
all_ = lambda a, b_: True
gpt = lambda m: m.startswith("gpt-")

def add_lpo(name, wave, exclude=()):
    M = {m: v for m, v in T[wave].items() if m not in exclude}
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 == l2: continue
        qn, qd = defaultdict(int), defaultdict(int)
        for m, (l, d) in M.items():
            if m in (m1, m2): continue
            for i, v in d.items():
                if v[1] is not None: qn[i] += v[1]; qd[i] += 1
        qs = sorted([i for i in qd if qd[i] >= 3], key=lambda i: (qn[i] / qd[i], i))
        Q = {i: min(4, r * 5 // len(qs)) for r, i in enumerate(qs)}
        for q in range(5):
            r = eng.add(wave, f"{name} Q{q+1}", m1, l1, d1, m2, l2, d2, [i for i in qs if Q[i] == q], min_n=5)
            if r is not None: groups.setdefault(f"{name} Q{q+1}", []).append(r)

def add_106(name, wave, cond):
    M = T[wave]; ids = [i for i in sorted(set().union(*[set(d) for _, (l, d) in M.items()])) if i in HARD]
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 != l2 and cond(m1, m2):
            r = eng.add(wave, name, m1, l1, d1, m2, l2, d2, ids, min_n=5)
            if r is not None: groups.setdefault(name, []).append(r)

TIERS = {"july": ("july-mid", ()), "august without GPT": ("aug-flag11", ("muse-spark-1.1", "gpt-5.6-sol")),
         "july without kimi": ("july-mid", ("kimi-k3",)), "august without GPT and kimi": ("aug-flag11", ("muse-spark-1.1", "gpt-5.6-sol", "kimi-k3"))}
for nm, (w, ex) in TIERS.items(): add_lpo(nm, w, ex)
add_106("106 july", "july-mid", all_)
add_106("106 august without GPT", "aug-flag11", lambda a, b_: not (gpt(a) or gpt(b_)))
eng.freeze(); C0 = eng.counts()
# Variant of the model fit only on the july fit cells (335 cells, of which july ones): august is out of sample for it.
fe = build_cells_frozen(T).freeze(); FC = fe.counts()
fsrc = np.array([c["src"] for c in fe.cells]); fh = np.array([c["band"] == "h106" for c in fe.cells])
with np.errstate(invalid="ignore", divide="ignore"): fa1, fa2 = FC["c1"] / FC["n"], FC["c2"] / FC["n"]
PJUL = fit(FC, np.nan_to_num(fa1), np.nan_to_num(fa2), fsrc == "july-mid", fh)
log(f"constants, fit on july only ({int((fsrc == 'july-mid').sum())} cells): k0={PJUL['k0']:.2f} k1={PJUL['k1']:.2f} r1={PJUL['r1']:.2f} eta={PJUL['eta']:.3f}")
PARAMSET = {"frozen": FROZEN, "july": PJUL}
cm1 = [c["m1"] for c in eng.cells]; cm2 = [c["m2"] for c in eng.cells]

def tier_rows(nm): return np.array(sum([groups.get(f"{nm} Q{q}", []) for q in range(1, 6)], []))

def resid(C, r, cw, P=FROZEN):
    """Mean residual of observed minus predicted accuracy, weighted by agreeing answers, and PPV."""
    n = C["n"][r]; ok = n > 0
    a1 = np.where(ok, C["c1"][r] / np.maximum(n, 1e-9), 0); a2 = np.where(ok, C["c2"][r] / np.maximum(n, 1e-9), 0)
    pr = predict(P, a1, a2, np.zeros(len(r), bool))["ppv"]
    K = C["rok_o"][r] * cw[r]; O = C["rres_o"][r] * cw[r]
    m = ok & (O > 0) & ~np.isnan(pr)
    if O[m].sum() == 0: return np.nan, np.nan
    return float((K[m] - O[m] * pr[m]).sum() / O[m].sum()), float(K[m].sum() / O[m].sum())

def q1(C, nm, cw):
    r = np.array(groups[f"{nm} Q1"]); k = (C["rok_o"][r] * cw[r]).sum(); o = (C["rres_o"][r] * cw[r]).sum()
    return k / o if o else np.nan, k, o

def lift(C, r, cw):
    w = cw[r]; ko = (C["rok_o"][r] * w).sum(); oo = (C["rres_o"][r] * w).sum()
    kc = ((C["rok"][r] - C["rok_o"][r]) * w).sum(); oc = ((C["rres"][r] - C["rres_o"][r]) * w).sum()
    if not oo or not oc or not kc: return np.nan, ko, oo, kc, oc
    return (ko / oo) / (kc / oc), ko, oo, kc, oc

one = np.ones(len(eng.cells)); rng = np.random.default_rng(SEED + 180)
BR = defaultdict(list)
PAIRS = [("august without GPT", "july"), ("august without GPT and kimi", "july without kimi")]
LIFT = ["106 july", "106 august without GPT", "july Q1", "august without GPT Q1"]
for b in range(B):
    wq = boot_q(eng, rng); wm = boot_m(rng); cw = np.array([wm[a] * wm[c] for a, c in zip(cm1, cm2)]); C = eng.counts(wq)
    for x, y in PAIRS:
        for pk, P in PARAMSET.items():
            rx, ry = resid(C, tier_rows(x), cw, P)[0], resid(C, tier_rows(y), cw, P)[0]
            BR[("resid", pk, x, y)].append(rx - ry)
        BR[("q1", x, y)].append(q1(C, x, cw)[0] - q1(C, y, cw)[0])
    for nm in TIERS: BR[("res1", nm)].append(resid(C, tier_rows(nm), cw)[0])
    for g in LIFT: BR[("lift", g)].append(lift(C, np.array(groups[g]), cw)[0])

log("A. Residual (observed minus accuracy of the agreeing answers predicted by the frozen model), all five quintiles of its own tier,")
log("   weighted by agreeing; the model does not know the tier. Interval: question x model, B =", B)
for nm in TIERS:
    r = tier_rows(nm); res, ppv = resid(C0, r, one); ci = pct(BR[("res1", nm)])
    rj = resid(C0, r, one, PJUL)[0]
    log(f"{nm} ¦ cells {len(r)} ¦ PPV {100*ppv:.1f}% ¦ residual {100*res:+.1f} pp. [{100*ci[0]:+.1f};{100*ci[1]:+.1f}] ¦ residual vs the july model {100*rj:+.1f}")
for pk, P in PARAMSET.items():
    for x, y in PAIRS:
        d = resid(C0, tier_rows(x), one, P)[0] - resid(C0, tier_rows(y), one, P)[0]; ci = pct(BR[("resid", pk, x, y)])
        log(f"tier, residual ({pk}): {x} minus {y}: {100*d:+.1f} pp. [{100*ci[0]:+.1f};{100*ci[1]:+.1f}]")
log("\nB. Hardest quintile of its own tier")
for nm in TIERS:
    p, k, o = q1(C0, nm, one); log(f"{nm} Q1 ¦ {int(k)}/{int(o)} = {100*p:.1f}%")
for x, y in PAIRS:
    d = q1(C0, x, one)[0] - q1(C0, y, one)[0]; ci = pct(BR[("q1", x, y)])
    log(f"Q1: {x} minus {y}: {100*d:+.1f} pp. [{100*ci[0]:+.1f};{100*ci[1]:+.1f}]")
log("\nC. Lift: accuracy of the released answer with the gate open / closed; interval question x model")
rows = []
for g in LIFT:
    L, ko, oo, kc, oc = lift(C0, np.array(groups[g]), one); ci = pct(BR[("lift", g)])
    log(f"{g} ¦ open {int(ko)}/{int(oo)}, closed {int(kc)}/{int(oc)} ¦ lift {L:.2f} [{ci[0]:.2f};{ci[1]:.2f}]")
    rows.append(dict(group=g, lift=L, lo=ci[0], hi=ci[1], K_open_n=ko, O_open_n=oo, K_closed_n=kc, O_closed_n=oc))
write_csv("18_tier_and_lift.csv", rows)
log("\nDone.")
