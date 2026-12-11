#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comparison with the error-overlap analysis of Goel et al. (2025). For each pair: a1, a2, A (both correct), F (same error), W (both wrong), κ_EM = (A+F-a1a2)/(1-a1a2), F/W, accuracy of agreeing, gain over the best, recall of disagreement at equal coverage.
Variants: with refusals in W and without. Panels of three: discrete κ as mean pairwise following Fleiss (Goel, app. A.2 in discrete form)."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
log = Log("09_r9_goel.txt"); T = load_all()
def noref(M): return {m: (l, {i: v for i, v in d.items() if not v[2]}) for m, (l, d) in M.items()}
SPEC = [("mid, july, SimpleQA", "july-mid", lambda i: i not in HARD), ("mid, july, h106", "july-mid", lambda i: i in HARD),
        ("local, july, SimpleQA", "july-local", lambda i: i not in HARD),
        ("flagship, august, SimpleQA", "aug-flag11", lambda i: i not in HARD), ("flagship, august, h106", "aug-flag11", lambda i: i in HARD),
        ("flagship, august, fresh", "aug-fresh", lambda i: True),
        ("flagship, october, strat", "oct-strat", lambda i: True), ("flagship, october, h106", "oct-hard106", lambda i: True), ("flagship, october, fresh", "oct-fresh", lambda i: True)]
def build(Tx):
    e = Engine(); gr = {}
    for name, w, f in SPEC:
        M = Tx[w]; ids = [i for i in sorted(set().union(*[set(d) for _, (l, d) in M.items()])) if f(i)]
        for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
            if l1 != l2:
                r = e.add(w, name, m1, l1, d1, m2, l2, d2, ids, min_n=20)
                if r is not None: gr.setdefault(name, []).append(r)
    return e.freeze(), gr
e1, g1 = build(T)
Tn = {k: noref(v) for k, v in T.items()}; e2, g2 = build(Tn)
GR = MODEL_GROUPS + [["gemma4:e4b", "llama3.2:3b", "phi4-mini", "qwen3:8b", "deepseek-r1:8b", "glm4:9b", "mistral"]]

def per_pair(C):
    with np.errstate(invalid="ignore", divide="ignore"):
        a1 = C["c1"] / C["n"]; a2 = C["c2"] / C["n"]; A = C["bc"] / C["n"]; F = C["obw"] / C["n"]; W = C["bw"] / C["n"]
        kem = (A + F - a1 * a2) / (1 - a1 * a2); fw = C["obw"] / C["bw"]
        ppv = C["obc"] / (C["obc"] + C["obw"]); best = np.maximum(a1, a2)
    return dict(a1=a1, a2=a2, A=A, F=F, W=W, kem=kem, fw=fw, ppv=ppv, lift=ppv - best)

def pooled(C, r, cw):
    r = np.array(r); w = cw[r]
    obw = (C["obw"][r] * w).sum(); bw = (C["bw"][r] * w).sum(); obc = (C["obc"][r] * w).sum(); n = (C["n"][r] * w).sum()
    A = (C["bc"][r] * w).sum() / n; F = obw / n
    a1 = (C["c1"][r] * w).sum() / n; a2 = (C["c2"][r] * w).sum() / n
    # mean κ_EM over pairs (pair weights), so as not to mix accuracies of different pairs
    with np.errstate(invalid="ignore", divide="ignore"):
        aa1 = C["c1"][r] / C["n"][r]; aa2 = C["c2"][r] / C["n"][r]; kk = (C["bc"][r] / C["n"][r] + C["obw"][r] / C["n"][r] - aa1 * aa2) / (1 - aa1 * aa2)
    ok = np.isfinite(kk) & (w > 0)
    return dict(fw=obw / bw if bw else np.nan, kem=(kk[ok] * w[ok]).sum() / w[ok].sum() if ok.any() else np.nan, ppv=obc / (obc + obw) if obc + obw else np.nan,
                rec=(C["rerr_c"][r] * w).sum() / (C["rerr"][r] * w).sum() if (C["rerr"][r] * w).sum() else np.nan, cov=(C["open"][r] * w).sum() / (C["nall"][r] * w).sum(),
                # throughput by error: P(open | error) / P(open). 1 = the gate is blind to errors
                epr=(((C["rerr"][r] - C["rerr_c"][r]) * w).sum() / (C["rerr"][r] * w).sum()) / ((C["open"][r] * w).sum() / (C["nall"][r] * w).sum()) if (C["rerr"][r] * w).sum() else np.nan)

for lab, E, G_ in (("with refusals in W (formula definition)", e1, g1), ("without refusals", e2, g2)):
    C0 = E.counts(); one = np.ones(len(E.cells)); m1 = [c["m1"] for c in E.cells]; m2 = [c["m2"] for c in E.cells]
    rng = np.random.default_rng(SEED + 90); st = {g_: defaultdict(list) for g_ in G_}; D = defaultdict(list)
    CTR = [("flagship, august, SimpleQA", "mid, july, SimpleQA"), ("flagship, august, h106", "mid, july, h106"), ("flagship, october, strat", "flagship, august, SimpleQA"),
           ("flagship, august, SimpleQA", "flagship, august, fresh"), ("flagship, october, strat", "flagship, october, fresh")]
    for b in range(B):
        wq = boot_q(E, rng); wm = boot_m(rng, GR); cw = np.array([wm[a] * wm[c] for a, c in zip(m1, m2)]); C = E.counts(wq); v = {}
        for g_, r in G_.items():
            if cw[np.array(r)].sum() == 0: continue
            v[g_] = pooled(C, r, cw)
            for k, x in v[g_].items(): st[g_][k].append(x)
        for x, y in CTR:
            if x in v and y in v:
                for k in ("fw", "kem", "epr"): D[(x, y, k)].append(v[x][k] - v[y][k])
    log(f"\n===== {lab}; interval question x model =====")
    log("group | pairs | F/W [95%] | κ_EM [95%] | coverage | PPV | recall | P(open_n|error)/P(open_n) [95%]")
    rows = []
    for g_, r in G_.items():
        p = pooled(C0, r, one); ci = {k: pct(st[g_][k]) for k in st[g_]}
        log(f"{g_} | {len(r)} | {p['fw']:.3f} [{ci['fw'][0]:.3f};{ci['fw'][1]:.3f}] | {p['kem']:.3f} [{ci['kem'][0]:.3f};{ci['kem'][1]:.3f}] | {p['cov']:.3f} | {p['ppv']:.3f} | {p['rec']:.3f} | {p['epr']:.3f} [{ci['epr'][0]:.3f};{ci['epr'][1]:.3f}]")
        rows.append(dict(group=g_, pairs=len(r), fw=p["fw"], fw_lo=ci["fw"][0], fw_hi=ci["fw"][1], kem=p["kem"], kem_lo=ci["kem"][0], kem_hi=ci["kem"][1], coverage=p["cov"], ppv=p["ppv"], recall=p["rec"], epr=p["epr"], epr_lo=ci["epr"][0], epr_hi=ci["epr"][1]))
    write_csv("09_r9_groups" + ("" if E is e1 else "_no_refusals") + ".csv", rows)
    log("differences:")
    for (x, y, k), v in D.items():
        a = pooled(C0, G_[x], one)[k]; b_ = pooled(C0, G_[y], one)[k]; c = pct(v)
        log(f"  {k}: {x} minus {y}: {a-b_:+.3f} [{c[0]:+.3f};{c[1]:+.3f}]")
    if E is e1:
        P = per_pair(C0); pr = []
        for j, c in enumerate(E.cells):
            pr.append(dict(group=c["band"], m1=c["m1"], m2=c["m2"], n=int(C0["n"][j]), a1=P["a1"][j], a2=P["a2"][j], A=P["A"][j], F=P["F"][j], W=P["W"][j], kappa_em=P["kem"][j], f_w=P["fw"][j], ppv=P["ppv"][j], gain=P["lift"][j], recall=C0["rerr_c"][j] / C0["rerr"][j] if C0["rerr"][j] else float("nan"), coverage=C0["open"][j] / C0["nall"][j]))
        write_csv("09_r9_by_pairs.csv", pr)

# Anchor pairs G: 752->58 and 65->19; equal coverage
log("\n===== Recall at equal coverage, reference pairs, pool Table-10 (1459) =====")
Cn = {m: cf.load_model(cf.FILES[m]) for m in ("kimi-k3", "deepseek-v4-pro", "gpt-5.6-sol")}
pool = [i for i in Cn["kimi-k3"] if all(i in Cn[m] and not cf.is_refusal(Cn[m][i]["answer"]) for m in Cn)]
log("pool", len(pool))
def anchor(M, a, b_):
    da, db = M[a][1], M[b_][1]
    ids = [i for i in pool if i in da and i in db]
    opn = [i for i in ids if open_gate(da[i][0], da[i][2], db[i][0], db[i][2])]
    cfr = [i for i in ids if da[i][1] is False and da[i][3] >= 80]; cfo = [i for i in cfr if i in set(opn)]
    errs = [i for i in ids if da[i][1] is False]; eo = [i for i in errs if i in set(opn)]
    return dict(ids=ids, opn=opn, cf=len(cfr), cf_o=len(cfo), err=len(errs), err_o=len(eo), da=da, db=db)
mid = anchor(T["july-mid"], "gpt-5-mini", "claude-haiku-4-5"); fl = anchor(T["aug-flag"], "gpt-5.6-sol", "claude-fable-5")
for lab, x in (("mid-tier pair", mid), ("flagship pair", fl)):
    log(f"{lab}: questions {len(x['ids'])}, open {len(x['opn'])} = {len(x['opn'])/len(x['ids']):.3f}; CF {x['cf']} -> {x['cf_o']} (trimmed {1-x['cf_o']/x['cf']:.3f}); all errors {x['err']} -> {x['err_o']} (recall {1-x['err_o']/x['err']:.3f}); P(open_n|error)/P(open_n) = {(x['err_o']/x['err'])/(len(x['opn'])/len(x['ids'])):.3f}")
# thinning the flagship to the coverage of the mid-tier: above min(conf)
r = np.random.default_rng(SEED + 91); o = sorted(fl["opn"], key=lambda i: (-min(fl["da"][i][3], fl["db"][i][3]), r.random()))
tgt = int(round(len(mid["opn"]) / len(mid["ids"]) * len(fl["ids"]))); th = set(o[:tgt])
e = [i for i in fl["ids"] if fl["da"][i][1] is False]; eo = [i for i in e if i in th]; cfr = [i for i in e if fl["da"][i][3] >= 80]; cfo = [i for i in cfr if i in th]
log(f"flagship at mid-tier coverage ({tgt}/{len(fl['ids'])}): recall {1-len(eo)/len(e):.3f}, CF trimmed {1-len(cfo)/max(len(cfr),1):.3f}; errors passed {len(eo)}; random thinning would give recall {1 - fl['err_o']/fl['err']*tgt/len(fl['opn']):.3f}")

# Coverage matching: all pairs of different labs, coverage bins, recall by tier
log("\n===== Recall by coverage bins, SimpleQA without 106 =====")
C0 = e1.counts(); rr = []
for lo, hi in ((0, .1), (.1, .2), (.2, .3), (.3, .4), (.4, .6), (.6, .8)):
    line = f"coverage [{lo},{hi}): "
    for g_ in ("mid, july, SimpleQA", "flagship, august, SimpleQA"):
        r_ = [j for j in g1[g_] if lo <= C0["open"][j] / C0["nall"][j] < hi]
        if r_:
            e_ = C0["rerr"][r_].sum(); c_ = C0["rerr_c"][r_].sum(); line += f"{g_[:14]}: pairs {len(r_)}, recall {c_/e_:.3f}, F/W {C0['obw'][r_].sum()/C0['bw'][r_].sum():.3f} | "
            rr.append(dict(bin=f"{lo}-{hi}", group=g_, pairs=len(r_), recall=c_ / e_, fw=C0["obw"][r_].sum() / C0["bw"][r_].sum()))
    log(line)
write_csv("09_r9_coverage_bins.csv", rr)

# Panels of three: discrete κ (mean pairwise)
log("\n===== κ for panels of three (mean pairwise c_obs and c_exp), on questions without 106 =====")
PAN = {"july US": ("july-mid", ["claude-haiku-4-5", "gpt-5-mini", "gemini-3.6-flash"]), "july CN": ("july-mid", ["deepseek-chat", "qwen-plus", "kimi-k3"]), "july cross-bloc": ("july-mid", ["claude-haiku-4-5", "deepseek-chat", "mistral-small"]),
       "august US": ("aug-flag11", ["claude-fable-5", "gpt-5.6-sol", "gemini-3.1-pro"]), "august CN": ("aug-flag11", ["deepseek-v4-pro", "qwen-max", "kimi-k3"]), "august cross-bloc": ("aug-flag11", ["claude-fable-5", "deepseek-v4-pro", "mistral-medium-3.5"]), "council": ("aug-flag11", ["kimi-k3", "deepseek-v4-pro", "gpt-5.6-sol"])}
for nm, (w, ms) in PAN.items():
    M = T[w]; cobs = []; cexp = []
    for a, b_ in itertools.combinations(ms, 2):
        da, db = M[a][1], M[b_][1]; ids = [i for i in da if i in db and i not in HARD and da[i][1] is not None and db[i][1] is not None]
        A_ = sum(da[i][1] and db[i][1] for i in ids) / len(ids); F_ = sum((not da[i][1]) and (not db[i][1]) and open_gate(da[i][0], da[i][2], db[i][0], db[i][2]) for i in ids) / len(ids)
        x = sum(da[i][1] for i in ids) / len(ids); y = sum(db[i][1] for i in ids) / len(ids); cobs.append(A_ + F_); cexp.append(x * y)
    co, ce = np.mean(cobs), np.mean(cexp); log(f"{nm}: c_obs {co:.3f}, c_exp {ce:.3f}, κ {(co-ce)/(1-ce):.3f}")
log("\nDone.")
