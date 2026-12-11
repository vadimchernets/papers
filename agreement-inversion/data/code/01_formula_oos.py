#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 1. Certification formula out of sample. Run: nice -n 19 /usr/bin/python3 01_formula_oos.py [B]
LOLO, LOMO, splits by wave, strict variant with separate questions, held-out sets with frozen constants.
Bootstrap: question, model, question x model; the fit is repeated in each replicate."""
import sys, os, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
log = Log("01_formula_oos.txt")
T = load_all()
eng = build_cells_frozen(T).freeze()
cells = eng.cells; N = len(cells)
log("cell_pairs:", N, "questions:", eng.nq, "engine", ENGINE_SHA[:16])
assert N == 335, N
src = np.array([c["src"] for c in cells]); bnd = np.array([c["band"] for c in cells])
M1 = np.array([c["m1"] for c in cells]); M2 = np.array([c["m2"] for c in cells]); L1 = np.array([c["l1"] for c in cells]); L2 = np.array([c["l2"] for c in cells])
sus = np.array([c["sus1"] or c["sus2"] for c in cells])
is_h = bnd == "h106"

def rates(C):
    with np.errstate(invalid="ignore", divide="ignore"):
        return C["c1"] / C["n"], C["c2"] / C["n"]

# ---------- 0. Reproducing the fit
C0 = eng.counts(); a1, a2 = rates(C0)
g = np.sqrt(a1 * a2); nh = ~is_h
K0, K1 = fit_kappa_exact(g[nh & (C0["bw"] > 0)], C0["obw"][nh & (C0["bw"] > 0)], C0["bw"][nh & (C0["bw"] > 0)])
R1 = fit_rho_exact(a1, a2, C0["bw"], C0["n"]); ETA = C0["obc"].sum() / C0["bc"].sum()
EH = (lgs(K0 + K1 * g[is_h]) * C0["bw"][is_h]).sum(); MH = C0["obw"][is_h].sum() / EH
log(f"grid as in the fit: k0={K0:.2f} k1={K1:.2f} r1={R1:.2f} eta={ETA:.10f} ({int(C0['obc'].sum())}/{int(C0['bc'].sum())}) mh={MH:.10f}")
log(f"parameter file:       k0={PARAMS['kappa_k0']:.2f} k1={PARAMS['kappa_k1']:.2f} r1={PARAMS['rho_r1']:.2f} eta={PARAMS['eta']:.10f} mh={PARAMS['h106_multiplier']:.10f}")
assert abs(K0 - PARAMS["kappa_k0"]) < 1e-9 and abs(K1 - PARAMS["kappa_k1"]) < 1e-9 and abs(R1 - PARAMS["rho_r1"]) < 1e-9
assert abs(ETA - PARAMS["eta"]) < 1e-9 and abs(MH - PARAMS["h106_multiplier"]) < 1e-9
Pn = fit(C0, a1, a2, np.ones(N, bool), is_h)
log(f"Newton on the same data (for replicates): k0={Pn['k0']:.3f} k1={Pn['k1']:.3f} r1={Pn['r1']:.2f} (matches the grid up to its step)")
log("CHECK PASSED: 335 cells and constants reproduced from the source files.\n")

# ---------- 1. folds
labs = sorted(set(L1) | set(L2)); models = sorted(set(M1) | set(M2))
F_LOLO = [(l, ~((L1 == l) | (L2 == l)), (L1 == l) | (L2 == l)) for l in labs]
F_LOMO = [(m, ~((M1 == m) | (M2 == m)), (M1 == m) | (M2 == m)) for m in models]
OCT = np.array([s.startswith("oct") for s in src]); AUG = np.array([s.startswith("aug") for s in src]); JUL = src == "july-mid"
FR = bnd == "fresh"
WS = {"july+august -> october": (JUL | AUG, OCT),
      "august -> october": (AUG, OCT),
      "july -> flagships (tier transfer)": (JUL, AUG | OCT),
      "flagships -> july (tier transfer)": (AUG | OCT, JUL),
      "without aug-flag -> aug-flag": (src != "aug-flag", src == "aug-flag"),
      "SimpleQA -> fresh (set transfer)": (~FR, FR)}
SCHEMES = {"LOLO": F_LOLO, "LOMO": F_LOMO}
for k, (tr, te) in WS.items(): SCHEMES["WS: " + k] = [(k, tr, te)]
STRICT = {"LOLO": F_LOLO, "LOMO": F_LOMO, "WS: july+august -> october": SCHEMES["WS: july+august -> october"]}
SUB = {"all": np.ones(N, bool), "mid tier (july)": JUL, "flagships (aug_oct)": AUG | OCT, "flagships without arms with possible search": (AUG | OCT) & ~sus, "october": OCT}
PRED_PPV = ["model", "indep", "best", "constant", "kappa0", "logitg"]; PRED_CF = ["model", "indep", "constant"]

def run(folds, Ctr, a1tr, a2tr, Cte, cw, minopen, collect=None, scheme=""):
    """Returns error sums {(sub, metric, pred): (Σ|e| weight, Σ weight)} and log loss."""
    S = defaultdict(float)
    oo = Cte["obc"] + Cte["obw"]
    with np.errstate(invalid="ignore", divide="ignore"):
        obs = Cte["obc"] / oo; ocov = oo / Cte["n"]; oflo = Cte["obw"] / Cte["n"]
    for name, tr, te0 in folds:
        te_all = te0 & (cw > 0) & (Cte["n"] > 0) & np.isfinite(a1tr) & np.isfinite(a2tr)
        if not te_all.any(): continue
        if not (tr & (cw > 0) & (Ctr["n"] > 0)).any(): continue
        P = fit(Ctr, np.nan_to_num(a1tr), np.nan_to_num(a2tr), tr, is_h, cw)
        aa1, aa2, hh = a1tr[te_all], a2tr[te_all], is_h[te_all]
        pr = {m: predict(P, aa1, aa2, hh, m) for m in ("model", "indep", "constant", "kappa0")}
        ppv = {m: pr[m]["ppv"] for m in pr}; ppv["best"] = np.maximum(aa1, aa2); ppv["logitg"] = predict_logitg(P, aa1, aa2)
        idx = np.where(te_all)[0]
        keep = oo[idx] >= minopen
        for sn, sm in SUB.items():
            s = sm[idx]
            w = cw[idx]
            for pm in PRED_PPV:
                v = ppv[pm]; ok = keep & s & np.isfinite(v)
                S[(sn, "ppv", pm, "e")] += (np.abs(v[ok] - obs[idx][ok]) * w[ok]).sum(); S[(sn, "ppv", pm, "w")] += w[ok].sum()
            for pm in PRED_CF:
                ok = s
                S[(sn, "cov", pm, "e")] += (np.abs(pr[pm]["cov"][ok] - ocov[idx][ok]) * w[ok]).sum(); S[(sn, "cov", pm, "w")] += w[ok].sum()
                S[(sn, "floor", pm, "e")] += (np.abs(pr[pm]["floor"][ok] - oflo[idx][ok]) * w[ok]).sum(); S[(sn, "floor", pm, "w")] += w[ok].sum()
                oc = Cte["obc"][idx][ok]; ow = Cte["obw"][idx][ok]; cl = Cte["n"][idx][ok] - oc - ow
                ll = oc * np.log(np.maximum(pr[pm]["oc"][ok], 1e-9)) + ow * np.log(np.maximum(pr[pm]["ow"][ok], 1e-9)) + cl * np.log(np.maximum(1 - pr[pm]["oc"][ok] - pr[pm]["ow"][ok], 1e-9))
                S[(sn, "ll", pm, "e")] -= (ll * w[ok]).sum(); S[(sn, "ll", pm, "w")] += (Cte["n"][idx][ok] * w[ok]).sum()
        if collect is not None:
            for j, ci in enumerate(idx):
                if not keep[j]: continue
                ab = max(aa1[j], aa2[j]); fl_p = pr["model"]["ow"][j] / (1 - ab) if ab < 1 else float("nan")
                nc = Cte["n"][ci]; wrongb = nc * (1 - ab)
                collect.append(dict(scheme=scheme, fold=name, src=src[ci], band=bnd[ci], m1=M1[ci], m2=M2[ci], n=int(nc), a1=float(aa1[j]), a2=float(aa2[j]), open_res=int(oo[ci]),
                                    ppv_obs=float(obs[ci]), ppv_model=float(ppv["model"][j]), ppv_indep=float(ppv["indep"][j]), ppv_best=float(ppv["best"][j]),
                                    cov_obs=float(ocov[ci]), cov_model=float(pr["model"]["cov"][j]), floor_obs=float(oflo[ci]), floor_model=float(pr["model"]["floor"][j]),
                                    flagged_obs=float(1 - Cte["obw"][ci] / wrongb) if wrongb > 0 else float("nan"), flagged_model=float(1 - fl_p), suspect=bool(sus[ci])))
    return S

def mae(S, sn, metric, pm):
    w = S.get((sn, metric, pm, "w"), 0)
    return S.get((sn, metric, pm, "e"), 0) / w if w > 0 else float("nan")

def split_masks(rng):
    A = np.zeros(eng.nq, bool)
    for ns in np.unique(eng.ns):
        idx = np.where(eng.ns == ns)[0]; rng.shuffle(idx); A[idx[:len(idx) // 2]] = True
    return A

def strict_eval(folds, w, cw, rng):
    A = split_masks(rng)
    CA = eng.counts(w * A); CB = eng.counts(w * (~A))
    a1A, a2A = rates(CA); a1B, a2B = rates(CB)
    S1 = run(folds, CA, a1A, a2A, CB, cw, 10); S2 = run(folds, CB, a1B, a2B, CA, cw, 10)
    S = defaultdict(float)
    for d in (S1, S2):
        for k, v in d.items(): S[k] += v
    return S

# ---------- 2. Point estimates
ones = np.ones(N); rows = []; collected = []
POINT = {}
t0 = time.time()
for sch, folds in SCHEMES.items():
    POINT[sch] = run(folds, C0, a1, a2, C0, ones, 20, collected, sch)
rng = np.random.default_rng(SEED)
for sch, folds in STRICT.items():
    acc = defaultdict(float)
    for _ in range(50):
        for k, v in strict_eval(folds, np.ones(eng.nq), ones, rng).items(): acc[k] += v
    POINT["strict, " + sch] = acc
log("point estimates in", round(time.time() - t0, 1), "s; folds LOLO", len(F_LOLO), "LOMO", len(F_LOMO))
write_csv("01_cells_out_of_sample.csv", collected)

# ---------- 3. Resampling
def replicate(mode, rng):
    wq = boot_q(eng, rng) if mode in ("Q", "QM") else np.ones(eng.nq)
    wm = boot_m(rng) if mode in ("M", "QM") else defaultdict(lambda: 1.0)
    cw = np.array([wm[a] * wm[b] for a, b in zip(M1, M2)])
    C = eng.counts(wq); x1, x2 = rates(C)
    out = {sch: run(folds, C, x1, x2, C, cw, 20) for sch, folds in SCHEMES.items()}
    for sch, folds in STRICT.items(): out["strict, " + sch] = strict_eval(folds, wq, cw, rng)
    return out

BOOT = {}
for mode, BB in (("QM", B), ("Q", B // 2), ("M", B // 2)):
    t0 = time.time(); rng = np.random.default_rng(SEED + {"QM": 0, "Q": 1, "M": 2}[mode]); store = defaultdict(list)
    for b in range(BB):
        R = replicate(mode, rng)
        for sch, S in R.items():
            for sn in SUB:
                for metric, preds in (("ppv", PRED_PPV), ("cov", PRED_CF), ("floor", PRED_CF), ("ll", PRED_CF)):
                    vals = {pm: mae(S, sn, metric, pm) for pm in preds}
                    for pm, v in vals.items(): store[(sch, sn, metric, pm)].append(v)
                    for pm in preds:
                        if pm != "model": store[(sch, sn, metric, "d:" + pm)].append(vals["model"] - vals[pm])
        if (b + 1) % 200 == 0: print(mode, b + 1, round(time.time() - t0), flush=True)
    BOOT[mode] = store

rows = []
for sch in POINT:
    for sn in SUB:
        for metric, preds in (("ppv", PRED_PPV), ("cov", PRED_CF), ("floor", PRED_CF), ("ll", PRED_CF)):
            for pm in preds:
                est = mae(POINT[sch], sn, metric, pm); w = POINT[sch].get((sn, metric, pm, "w"), 0)
                r = dict(scheme=sch, subsample=sn, metric=metric, predictor=pm, value=est, cells_weight=float(w))
                for mode in BOOT:
                    lo, hi = pct(BOOT[mode].get((sch, sn, metric, pm), [])); r[f"lo_{mode}"] = lo; r[f"hi_{mode}"] = hi
                if pm != "model":
                    r["diff_formula_minus"] = mae(POINT[sch], sn, metric, "model") - est
                    for mode in BOOT:
                        lo, hi = pct(BOOT[mode].get((sch, sn, metric, "d:" + pm), [])); r[f"d_lo_{mode}"] = lo; r[f"d_hi_{mode}"] = hi
                rows.append(r)
F = ["scheme", "subsample", "metric", "predictor", "value", "cells_weight", "lo_QM", "hi_QM", "lo_Q", "hi_Q", "lo_M", "hi_M", "diff_formula_minus", "d_lo_QM", "d_hi_QM", "d_lo_Q", "d_hi_Q", "d_lo_M", "d_hi_M"]
write_csv("01_formula_out_of_sample.csv", rows, F)

def get(sch, sn, metric, pm):
    for r in rows:
        if r["scheme"] == sch and r["subsample"] == sn and r["metric"] == metric and r["predictor"] == pm: return r

log(f"\n== MAE PPV out of sample, cells with >= 20 open (in strict >= 10 per half). B={B}; interval question x model ==")
log("scheme | subsample | formula [95%] | independent | best | const_k | κ=0 | logit g | diff. vs independent [95%] | diff. vs best [95%]")
for sch in POINT:
    for sn in SUB:
        m = get(sch, sn, "ppv", "model")
        if not (m and m["value"] == m["value"]): continue
        i = get(sch, sn, "ppv", "indep"); b = get(sch, sn, "ppv", "best"); c = get(sch, sn, "ppv", "constant"); k = get(sch, sn, "ppv", "kappa0"); lg_ = get(sch, sn, "ppv", "logitg")
        log(f"{sch:40s} | {sn:38s} | {m['value']:.3f} [{m['lo_QM']:.3f};{m['hi_QM']:.3f}] | {i['value']:.3f} | {b['value']:.3f} | {c['value']:.3f} | {k['value']:.3f} | {lg_['value']:.3f} | {i['diff_formula_minus']:+.3f} [{i['d_lo_QM']:+.3f};{i['d_hi_QM']:+.3f}] | {b['diff_formula_minus']:+.3f} [{b['d_lo_QM']:+.3f};{b['d_hi_QM']:+.3f}]")

log("\n== Width by cluster (LOLO, all, difference formula minus best / minus independent) ==")
for sch in ("LOLO", "LOMO", "WS: july+august -> october"):
    i = get(sch, "all", "ppv", "indep"); b = get(sch, "all", "ppv", "best")
    log(sch, f"vs best: Q[{b['d_lo_Q']:+.3f};{b['d_hi_Q']:+.3f}] M[{b['d_lo_M']:+.3f};{b['d_hi_M']:+.3f}] QM[{b['d_lo_QM']:+.3f};{b['d_hi_QM']:+.3f}]",
        f"| vs independent: Q[{i['d_lo_Q']:+.3f};{i['d_hi_Q']:+.3f}] M[{i['d_lo_M']:+.3f};{i['d_hi_M']:+.3f}] QM[{i['d_lo_QM']:+.3f};{i['d_hi_QM']:+.3f}]")

log("\n== Coverage, floor, log loss out of sample (all cells, QM) ==")
for sch in ("LOLO", "LOMO", "WS: july+august -> october", "strict, LOLO", "strict, LOMO", "strict, WS: july+august -> october"):
    for metric in ("cov", "floor", "ll"):
        s = " | ".join(f"{pm} {get(sch,'all',metric,pm)['value']:.4f}" for pm in PRED_CF)
        i = get(sch, "all", metric, "indep")
        log(f"{sch:40s} {metric:6s} {s} | diff. vs indep. {i['diff_formula_minus']:+.4f} [{i['d_lo_QM']:+.4f};{i['d_hi_QM']:+.4f}]")

# ---------- 4. Verdict by the declared criterion
crit = ["LOLO", "LOMO", "WS: july+august -> october"]
log("\n== Verdict by the pre-declared criterion ==")
wb = wi = 0
for sch in crit:
    b = get(sch, "all", "ppv", "best"); i = get(sch, "all", "ppv", "indep")
    ob = b["d_hi_QM"] < 0; oi = i["d_hi_QM"] < 0; wb += ob; wi += oi
    log(f"{sch}: versus best {'yes' if ob else 'no'} ({b['diff_formula_minus']:+.3f} [{b['d_lo_QM']:+.3f};{b['d_hi_QM']:+.3f}]); versus independent {'yes' if oi else 'no'} ({i['diff_formula_minus']:+.3f} [{i['d_lo_QM']:+.3f};{i['d_hi_QM']:+.3f}])")
v = "holds" if wb == 3 and wi == 3 else ("does not hold" if wb == 0 and wi == 0 else "holds partially")
log("result:", v, f"(versus best {wb}/3, versus independent {wi}/3)")

# ---------- 5. Regimes out of sample (pointwise)
log("\n== Regime match I/II/III/partial: predicted out of sample versus observed (difference is taken against the more accurate model) ==")
for sch in ("LOLO", "WS: july+august -> october"):
    tab = defaultdict(int); tot = ok = 0
    for r in collected:
        if r["scheme"] != sch: continue
        ab = max(r["a1"], r["a2"])
        po = regime(r["ppv_obs"], r["ppv_obs"] - ab, r["flagged_obs"]); pm = regime(r["ppv_model"], r["ppv_model"] - ab, r["flagged_model"])
        tab[(po, pm)] += 1; tot += 1; ok += po == pm
    log(sch, f"matched {ok}/{tot}", dict(tab))

# ---------- 6. Held-out sets with frozen constants: they were not in the fit
ho = Engine()
A = T["aug-flag11"]; ids = sorted(set().union(*[set(d) for _, (l, d) in A.items()]))
for b_ in ("Q1", "Q23", "Q45", "h106"):
    ib = [i for i in ids if band(i) == b_]
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(A.items()), 2):
        if l1 != l2 and (m1 in FILES11_EXTRA or m2 in FILES11_EXTRA): ho.add("aug-flag11", b_, m1, l1, d1, m2, l2, d2, ib, min_n=15)
Lc = T["july-local"]; ids = sorted(set().union(*[set(d) for _, (l, d) in Lc.items()]))
for b_ in ("Q1", "Q23", "Q45", "h106"):
    ib = [i for i in ids if band(i) == b_]
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(Lc.items()), 2):
        if l1 != l2: ho.add("july-local", b_, m1, l1, d1, m2, l2, d2, ib, min_n=15)
Pr = T["product"]; ids = sorted(set().union(*[set(d) for _, (l, d) in Pr.items()]))
for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(Pr.items()), 2):
    if l1 != l2: ho.add("product", "product", m1, l1, d1, m2, l2, d2, ids, min_n=15)
for s_ in ("fresh", "hard106", "strat"):
    t_ = "oct-" + s_; O = T[t_]; ids = sorted(set().union(*[set(d) for _, (l, d) in O.items()]))
    gr = {"fresh": ids} if s_ == "fresh" else {b_: [i for i in ids if band(i) == b_] for b_ in ("Q1", "Q23", "Q45", "h106")}
    for b_, ib in gr.items():
        for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(O.items()), 2):
            if l1 == l2: ho.add(t_, b_, m1, l1, d1, m2, l2, d2, ib, min_n=15)
ho.freeze()
hc = ho.cells; hsrc = np.array([("one lab, october" if c["src"].startswith("oct") else {"aug-flag11": "ERNIE and Muse, august", "july-local": "7 local, july", "product": "product facts"}[c["src"]]) for c in hc])
hh = np.array([c["band"] == "h106" for c in hc])
HG = [["gemma4:e4b", "llama3.2:3b", "phi4-mini", "qwen3:8b", "deepseek-r1:8b", "glm4:9b", "mistral"], list(PROD_NAME.values()),
      ["kimi-k3", "deepseek-v4-pro", "gpt-5.6-sol", "grok-4.5", "claude-fable-5", "gemini-3.1-pro", "glm-5.2", "mistral-medium-3.5", "qwen-max", "ernie-4.5-vl-424b", "muse-spark-1.1"],
      ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "claude-opus-5-5", "claude-fable-5-1"]]
hm1 = [c["m1"] for c in hc]; hm2 = [c["m2"] for c in hc]
def ho_eval(wq, wm, collect=None):
    C = ho.counts(wq); cw = np.array([wm[a] * wm[b] for a, b in zip(hm1, hm2)])
    x1, x2 = rates(C); oo = C["obc"] + C["obw"]
    with np.errstate(invalid="ignore", divide="ignore"): obs = C["obc"] / oo
    res = {}
    for s in np.unique(hsrc):
        for minopen in (20,):
            k = (hsrc == s) & (oo >= minopen) & (cw > 0) & np.isfinite(x1) & np.isfinite(x2)
            if not k.any():
                res[s] = (np.nan, np.nan, np.nan, np.nan, 0); continue
            pm = predict(FROZEN, x1[k], x2[k], hh[k], "model")["ppv"]; pi = predict(FROZEN, x1[k], x2[k], hh[k], "indep")["ppv"]; pb = np.maximum(x1[k], x2[k])
            w = cw[k]
            f = lambda p: float((np.abs(p - obs[k]) * w).sum() / w.sum())
            res[s] = (f(pm), f(pi), f(pb), float(np.mean(pm - obs[k])), int(k.sum()))
            if collect is not None:
                for ci, a, b, c in zip(np.where(k)[0], pm, pi, pb):
                    collect.append(dict(set=s, band=hc[ci]["band"], m1=hm1[ci], m2=hm2[ci], n=int(C["n"][ci]), a1=x1[ci], a2=x2[ci], open_res=int(oo[ci]), ppv_obs=obs[ci], ppv_model=a, ppv_indep=b, ppv_best=c,
                                        cov_obs=oo[ci] / C["n"][ci], cov_model=float(predict(FROZEN, x1[ci:ci+1], x2[ci:ci+1], hh[ci:ci+1], "model")["cov"][0])))
    return res
coll = []
pt = ho_eval(np.ones(ho.nq), defaultdict(lambda: 1.0), coll)
write_csv("01_heldout_cells.csv", coll)
rng = np.random.default_rng(SEED + 7); st = defaultdict(list)
for b in range(B):
    r = ho_eval(boot_q(ho, rng), boot_m(rng, HG))
    for s, v in r.items():
        st[s].append((v[0], v[1], v[2], v[0] - v[1], v[0] - v[2]))
log("\n== Held-out sets, constants frozen (05.11), not fitted on these data; cells with >= 20 open; interval question x model ==")
log("set | cells | formula [95%] | independent | best | diff. vs indep. [95%] | diff. vs best [95%] | mean shift (pred. minus obs.)")
hrows = []
for s, v in pt.items():
    A_ = np.array(st[s])
    ci = [pct(A_[:, j]) for j in range(5)]
    log(f"{s} | {v[4]} | {v[0]:.3f} [{ci[0][0]:.3f};{ci[0][1]:.3f}] | {v[1]:.3f} | {v[2]:.3f} | {v[0]-v[1]:+.3f} [{ci[3][0]:+.3f};{ci[3][1]:+.3f}] | {v[0]-v[2]:+.3f} [{ci[4][0]:+.3f};{ci[4][1]:+.3f}] | {v[3]:+.3f}")
    hrows.append(dict(set=s, cells=v[4], mae_formula=v[0], lo=ci[0][0], hi=ci[0][1], mae_independent=v[1], mae_best=v[2], d_ind=v[0]-v[1], d_ind_lo=ci[3][0], d_ind_hi=ci[3][1], d_bst=v[0]-v[2], d_bst_lo=ci[4][0], d_bst_hi=ci[4][1], shift=v[3]))
write_csv("01_heldout_sets.csv", hrows)
log("\nDone.")
