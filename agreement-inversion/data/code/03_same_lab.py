#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 3. Same-lab pairs versus different-lab pairs. October only: no other waves have two models from one lab.
Common questions of the five models on each set, as in d48. The one listed first is released. Bootstrap by question (too few models for clustering by model)."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
log = Log("03_same_lab.txt")
T = load_all()
FIVE = ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "claude-opus-5-5", "claude-fable-5-1"]
PAIRS = [("gpt-6.1-sol", "gpt-6-astra", "same"), ("gpt-6.1-sol", "gpt-6-sol", "same"), ("gpt-6-astra", "gpt-6-sol", "same"), ("claude-fable-5-1", "claude-opus-5-5", "same"),
         ("gpt-6.1-sol", "claude-opus-5-5", "different"), ("gpt-6.1-sol", "claude-fable-5-1", "different"), ("gpt-6-astra", "claude-opus-5-5", "different"), ("gpt-6-astra", "claude-fable-5-1", "different"),
         ("gpt-6-sol", "claude-opus-5-5", "different"), ("gpt-6-sol", "claude-fable-5-1", "different")]
SETS = ["fresh", "hard106", "strat"]
eng = Engine(); meta = []; IDS = {}
for s in SETS:
    M = T["oct-" + s]
    ids = sorted(set.intersection(*[set(M[m][1]) for m in FIVE])); IDS[s] = ids
    for a, b_, kind in PAIRS:
        eng.add("oct-" + s, s, a, M[a][0], M[a][1], b_, M[b_][0], M[b_][1], ids, released=a)
        meta.append((s, a, b_, kind))
eng.freeze()
log("common questions:", {s: len(v) for s, v in IDS.items()})
C0 = eng.counts()
def pooled(C, rows):
    s = {k: C[k][rows].sum() for k in KEYS}
    return s
def summ(s):
    return dict(cov=s["open"] / s["nall"], ppv=s["rok_o"] / s["rres_o"] if s["rres_o"] else np.nan, acc=s["rok"] / s["rres"],
                flg=s["rerr_c"] / s["rerr"] if s["rerr"] else np.nan, fl=s["fl_any"] / s["nall"], cfo=s["cf_o"] / s["conf_o"] if s["conf_o"] else np.nan)
# rows: each pair on each set and pool over the three sets
RW = []
for j, (s, a, b_, k) in enumerate(meta): RW.append((s, a, b_, k, [j]))
for a, b_, k in PAIRS:
    RW.append(("all 3 sets", a, b_, k, [j for j, m in enumerate(meta) if m[1] == a and m[2] == b_]))
rng = np.random.default_rng(SEED + 30); store = [[] for _ in RW]
for b in range(B):
    C = eng.counts(boot_q(eng, rng))
    for r, x in enumerate(RW):
        store[r].append(summ(pooled(C, x[4])))
out = []
log("set | pair | lab | coverage [95%] | PPV (K/O) [Wilson] | solo released. | Δ_rel [95%] | released errors caught. [95%] | matched both wrong | CF after | formula: coverage, PPV")
for r, (s, a, b_, k, rows) in enumerate(RW):
    S = pooled(C0, rows); p = summ(S); arr = store[r]
    cc = pct([q["cov"] for q in arr]); cd = pct([q["ppv"] - q["acc"] for q in arr]); cf_ = pct([q["flg"] for q in arr])
    fp = ""
    if s != "all 3 sets":
        A = C0["c1"][rows[0]] / C0["n"][rows[0]]; B2 = C0["c2"][rows[0]] / C0["n"][rows[0]]
        pr = predict(FROZEN, np.array([A]), np.array([B2]), np.array([s == "hard106"]))
        fp = f"{pr['cov'][0]:.3f}, {pr['ppv'][0]:.3f}"
    log(f"{s} | {a}+{b_} | {k} | {p['cov']:.3f} [{cc[0]:.3f};{cc[1]:.3f}] | {fmtp(int(S['rok_o']), int(S['rres_o']))} | {int(S['rok'])}/{int(S['rres'])}={p['acc']:.3f} | {p['ppv']-p['acc']:+.3f} [{cd[0]:+.3f};{cd[1]:+.3f}] | {int(S['rerr_c'])}/{int(S['rerr'])}={p['flg']:.3f} [{cf_[0]:.3f};{cf_[1]:.3f}] | {int(S['fl_any'])} | {int(S['cf_o'])}/{int(S['conf_o'])} | {fp}")
    out.append(dict(set=s, released=a, partner=b_, labs=k, open=int(S["open"]), questions=int(S["nall"]), coverage=p["cov"], cov_lo=cc[0], cov_hi=cc[1], K=int(S["rok_o"]), O=int(S["rres_o"]), ppv=p["ppv"],
                    w_lo=wilson(S["rok_o"], S["rres_o"])[1], w_hi=wilson(S["rok_o"], S["rres_o"])[2], solo_correct=int(S["rok"]), solo_resolved=int(S["rres"]), d_rel=p["ppv"] - p["acc"], d_lo=cd[0], d_hi=cd[1], caught=int(S["rerr_c"]), errors=int(S["rerr"]), caught_lo=cf_[0], caught_hi=cf_[1], both_wrong_agree=int(S["fl_any"]), formula=fp))
write_csv("03_lab_pairs.csv", out)

# Direct contrasts with the same released model
log("\n== Contrast: same released GPT, same-lab partner minus partner-Claude (all 3 sets and by set), bootstrap by question ==")
CON = [("gpt-6.1-sol", "gpt-6-astra", "claude-opus-5-5"), ("gpt-6.1-sol", "gpt-6-astra", "claude-fable-5-1"), ("gpt-6.1-sol", "gpt-6-sol", "claude-opus-5-5"), ("gpt-6.1-sol", "gpt-6-sol", "claude-fable-5-1"), ("gpt-6-astra", "gpt-6-sol", "claude-opus-5-5")]
idx = {(m[0], m[1], m[2]): j for j, m in enumerate(meta)}
rc = []
rng = np.random.default_rng(SEED + 31); W = [boot_q(eng, rng) for _ in range(B)]
CS = [eng.counts(w) for w in W]
for rel, same, cross in CON:
    for s in SETS + ["all 3 sets"]:
        ss = SETS if s == "all 3 sets" else [s]
        r1 = [idx[(q, rel, same)] for q in ss]; r2 = [idx[(q, rel, cross)] for q in ss]
        p1 = summ(pooled(C0, r1)); p2 = summ(pooled(C0, r2))
        d = {k: [] for k in ("cov", "ppv", "flg")}
        for C in CS:
            x, y = summ(pooled(C, r1)), summ(pooled(C, r2))
            for k in d: d[k].append(x[k] - y[k])
        c = {k: pct(d[k]) for k in d}
        log(f"{rel}: {same} minus {cross} | {s} | coverage {p1['cov']-p2['cov']:+.3f} [{c['cov'][0]:+.3f};{c['cov'][1]:+.3f}] | PPV {p1['ppv']-p2['ppv']:+.3f} [{c['ppv'][0]:+.3f};{c['ppv'][1]:+.3f}] | caught {p1['flg']-p2['flg']:+.3f} [{c['flg'][0]:+.3f};{c['flg'][1]:+.3f}]")
        rc.append(dict(released=rel, same=same, cross=cross, set=s, d_coverage=p1["cov"] - p2["cov"], d_cov_lo=c["cov"][0], d_cov_hi=c["cov"][1], d_ppv=p1["ppv"] - p2["ppv"], d_ppv_lo=c["ppv"][0], d_ppv_hi=c["ppv"][1], d_caught=p1["flg"] - p2["flg"], d_catch_lo=c["flg"][0], d_catch_hi=c["flg"][1]))
write_csv("03_contrasts.csv", rc)

# Equal coverage: thin the single-lab gate by min(conf) to the coverage of the different-lab pair.
log("\n== Equal coverage: GPT+GPT thinned by min(conf) and GPT solo by conf to the coverage of the pair with Claude; the same released answer ==")
def eq_cov(rel, same, cross, s):
    M = T["oct-" + s]; ids = IDS[s]; d = M[rel][1]; ds = M[same][1]; dc = M[cross][1]
    op_c = [i for i in ids if open_gate(d[i][0], d[i][2], dc[i][0], dc[i][2])]
    op_s = [i for i in ids if open_gate(d[i][0], d[i][2], ds[i][0], ds[i][2])]
    target = len(op_c)
    r = np.random.default_rng(SEED + 32)
    def topn(lst, score):
        t = sorted(lst, key=lambda i: (-score(i), r.random()))
        return t[:target]
    th = topn(op_s, lambda i: min(d[i][3], ds[i][3]))
    so = topn(ids, lambda i: d[i][3])
    def ppv(lst):
        res = [d[i][1] for i in lst if d[i][1] is not None]
        return sum(res), len(res)
    return target, ppv(op_c), ppv(op_s), ppv(th), ppv(so), len(op_s), op_c, th, so, d
rq = []
for rel, same, cross in CON[:4]:
    for s in SETS:
        t, pc, ps, pt, po, ns_, op_c, th, so, d = eq_cov(rel, same, cross, s)
        # difference by question (resampling)
        ids = IDS[s]; ix = {i: k for k, i in enumerate(ids)}
        res = np.array([d[i][1] if d[i][1] is not None else -1 for i in ids], float); ok = (res == 1).astype(float); rs = (res >= 0).astype(float)
        mc = np.zeros(len(ids)); mt = np.zeros(len(ids)); mo = np.zeros(len(ids))
        for i in op_c: mc[ix[i]] = 1
        for i in th: mt[ix[i]] = 1
        for i in so: mo[ix[i]] = 1
        rg = np.random.default_rng(SEED + 33); D1 = []; D2 = []
        for _ in range(2000):
            w = rg.multinomial(len(ids), np.ones(len(ids)) / len(ids))
            f = lambda m: (w * m * ok).sum() / max((w * m * rs).sum(), 1)
            D1.append(f(mc) - f(mt)); D2.append(f(mc) - f(mo))
        c1, c2 = pct(D1), pct(D2)
        log(f"{rel} | {s} | coverage {t}/{len(ids)} | with {cross}: {fmtp(*pc)} | with {same} without thinning ({ns_}): {fmtp(*ps)} | with {same} thinned: {fmtp(*pt)} | solo by conf: {fmtp(*po)} | different minus same {pc[0]/max(pc[1],1)-pt[0]/max(pt[1],1):+.3f} [{c1[0]:+.3f};{c1[1]:+.3f}] | different minus solo {pc[0]/max(pc[1],1)-po[0]/max(po[1],1):+.3f} [{c2[0]:+.3f};{c2[1]:+.3f}]")
        rq.append(dict(released=rel, partner_same=same, partner_cross=cross, set=s, covered=t, questions=len(ids), cross_K=pc[0], cross_O=pc[1], same_K=ps[0], same_O=ps[1], thin_K=pt[0], thin_O=pt[1], solo_K=po[0], solo_O=po[1], d_same=pc[0]/max(pc[1],1)-pt[0]/max(pt[1],1), d1_lo=c1[0], d1_hi=c1[1], d_solo=pc[0]/max(pc[1],1)-po[0]/max(po[1],1), d2_lo=c2[0], d2_hi=c2[1]))
write_csv("03_equal_coverage.csv", rq)
log("\nDone.")
