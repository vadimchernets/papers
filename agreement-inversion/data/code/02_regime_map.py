#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 2. Regime map: tier x difficulty x set. Coverage, accuracy of matched, lift over the best single, intervals.
Cells: all pairs of different labs; the more accurate member of the pair on the cell is released. Pooled by pairs. Bootstrap question x model."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
log = Log("02_regime_map.txt")
T = load_all()
eng = Engine()
SPEC = []   # (tier, set, difficulty, wave, ids-function)
def add_wave(tier, setname, wave, bands):
    M = T[wave]
    ids = sorted(set().union(*[set(d) for _, (l, d) in M.items()]))
    for bn, f in bands.items():
        ib = [i for i in ids if f(i)]
        for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
            if l1 != l2:
                r = eng.add(wave, bn, m1, l1, d1, m2, l2, d2, ib, min_n=5)
                if r is not None: eng.cells[-1]["tier"] = tier; eng.cells[-1]["set"] = setname
BQ = {"Q1 (without 106)": lambda i: band(i) == "Q1", "h106": lambda i: i in HARD, "Q2-3": lambda i: band(i) == "Q23", "Q4-5": lambda i: band(i) == "Q45", "whole set": lambda i: True}
ALL = {"whole set": lambda i: True}
add_wave("mid, july", "SimpleQA", "july-mid", BQ)
add_wave("local, july", "SimpleQA", "july-local", BQ)
add_wave("flagship, august", "SimpleQA", "aug-flag11", BQ)
add_wave("flagship, august", "fresh_100", "aug-fresh", ALL)
add_wave("flagship, october", "SimpleQA strat-300", "oct-strat", {k: v for k, v in BQ.items() if k != "h106"})
add_wave("flagship, october", "hard 106", "oct-hard106", {"h106": lambda i: True})
add_wave("flagship, october", "fresh_100", "oct-fresh", ALL)
add_wave("mixed, august (Opus, GPT-5.4, Grok, qwen-plus, glm-4.5, mistral-small)", "product 267", "product", ALL)
eng.freeze(); cells = eng.cells
sus = np.array([c["sus1"] or c["sus2"] for c in cells])
log("cells", len(cells), "questions", eng.nq)

# map rows
keys = []
for c in cells:
    k = (c["tier"], c["set"], c["band"])
    if k not in keys: keys.append(k)
ROWS = []
for k in keys:
    idx = np.array([j for j, c in enumerate(cells) if (c["tier"], c["set"], c["band"]) == k])
    ROWS.append((k, "all arms", idx))
    idc = idx[~sus[idx]]
    if len(idc) and len(idc) < len(idx): ROWS.append((k, "without arms with possible search", idc))
m1 = [c["m1"] for c in cells]; m2 = [c["m2"] for c in cells]

def stat(C, idx, cw):
    w = cw[idx]
    s = {k: float((C[k][idx] * w).sum()) for k in KEYS}
    cov = s["open"] / s["nall"] if s["nall"] else np.nan
    ppv = s["rok_o"] / s["rres_o"] if s["rres_o"] else np.nan
    acc = s["rok"] / s["rres"] if s["rres"] else np.nan
    flg = s["rerr_c"] / s["rerr"] if s["rerr"] else np.nan
    non = (s["rok"] - s["rok_o"]) / (s["rres"] - s["rres_o"]) if (s["rres"] - s["rres_o"]) > 0 else np.nan
    cf0 = s["cf"] / s["conf"] if s["conf"] else np.nan; cf1 = s["cf_o"] / s["conf_o"] if s["conf_o"] else np.nan
    return dict(cov=cov, ppv=ppv, acc=acc, drel=ppv - acc, flagged=flg, fl_any=s["fl_any"] / s["nall"] if s["nall"] else np.nan,
                fl80=s["fl80"] / s["nall"] if s["nall"] else np.nan, lift=ppv / non if non and non > 0 else np.nan, cf0=cf0, cf1=cf1, n=s["nall"], k=s["rok_o"], o=s["rres_o"])

C0 = eng.counts(); one = np.ones(len(cells))
pt = [stat(C0, idx, one) for _, _, idx in ROWS]

# best single in the tier on this cell: fixed at the point (without reselection in replicates)
def tier_best(k, idx):
    """maximum accuracy of the released model among the pairs of this row"""
    best = None
    for j in idx:
        a = C0["rok"][j] / C0["rres"][j] if C0["rres"][j] else -1
        if best is None or a > best[0]: best = (a, j, cells[j]["released"])
    return best
BEST = [tier_best(k, idx) for k, _, idx in ROWS]

rng = np.random.default_rng(SEED + 20)
G = MODEL_GROUPS + [["gemma4:e4b", "llama3.2:3b", "phi4-mini", "qwen3:8b", "deepseek-r1:8b", "glm4:9b", "mistral"], list(PROD_NAME.values())]
store = [defaultdict(list) for _ in ROWS]
for b in range(B):
    wq = boot_q(eng, rng); wm = boot_m(rng, G)
    cw = np.array([wm[a] * wm[c] for a, c in zip(m1, m2)])
    C = eng.counts(wq)
    for r, (_, _, idx) in enumerate(ROWS):
        if cw[idx].sum() == 0: continue
        s = stat(C, idx, cw)
        for k in ("cov", "ppv", "acc", "drel", "flagged", "fl80", "fl_any", "lift", "cf0", "cf1"): store[r][k].append(s[k])
        j = BEST[r][1]
        if C["rres"][j] > 0: store[r]["dbest"].append(s["ppv"] - C["rok"][j] / C["rres"][j])

rows = []
log("tier | set | difficulty | arms | pairs | coverage [95%] | PPV [95%] (K/O) | released acc.. | Δ_rel [95%] | best single | Δ vs best [95%] | lift open/closed | errors caught | floor80 | CF before_after | mode")
for r, ((tier, st, bn), arms, idx) in enumerate(ROWS):
    p = pt[r]; S = store[r]; ci = lambda k: pct(S[k])
    a, j, nm = BEST[r]
    dbest = p["ppv"] - a; cd = ci("dbest")
    rg = regime(p["ppv"], p["drel"], p["flagged"])
    log(f"{tier[:18]} | {st} | {bn} | {arms[:9]} | {len(idx)} | {p['cov']:.3f} [{ci('cov')[0]:.3f};{ci('cov')[1]:.3f}] | {p['ppv']:.3f} [{ci('ppv')[0]:.3f};{ci('ppv')[1]:.3f}] ({int(p['k'])}/{int(p['o'])}) | {p['acc']:.3f} | {p['drel']:+.3f} [{ci('drel')[0]:+.3f};{ci('drel')[1]:+.3f}] | {nm} {a:.3f} | {dbest:+.3f} [{cd[0]:+.3f};{cd[1]:+.3f}] | {p['lift']:.2f} | {p['flagged']:.3f} | {p['fl80']:.3f} | {p['cf0']:.3f}->{p['cf1']:.3f} | {rg}")
    rows.append(dict(tier=tier, set=st, difficulty=bn, arms=arms, pairs=len(idx), pair_questions=int(p["n"]), coverage=p["cov"], cov_lo=ci("cov")[0], cov_hi=ci("cov")[1], ppv=p["ppv"], ppv_lo=ci("ppv")[0], ppv_hi=ci("ppv")[1],
                     K=int(p["k"]), O=int(p["o"]), acc_released=p["acc"], d_rel=p["drel"], d_rel_lo=ci("drel")[0], d_rel_hi=ci("drel")[1], best_single=nm, acc_best=a, d_to_best=dbest, d_to_best_lo=cd[0], d_to_best_hi=cd[1],
                     lift=p["lift"], caught=p["flagged"], caught_lo=ci("flagged")[0], caught_hi=ci("flagged")[1], floor_conf80=p["fl80"], floor_any=p["fl_any"], cf_before=p["cf0"], cf_after=p["cf1"], mode=rg))
write_csv("02_regime_map.csv", rows)

# Anchor pairs: Wilson and bootstrap by question
ANC = [("july gpt-5-mini+haiku", "july-mid", "gpt-5-mini", "claude-haiku-4-5"), ("august gpt-5.6-sol+fable-5", "aug-flag", "gpt-5.6-sol", "claude-fable-5"),
       ("august fresh gpt-5.6-sol(API)+fable-5", "aug-fresh", "gpt-5.6-sol", "claude-fable-5"),
       ("october fresh 6.1-sol+opus", "oct-fresh", "gpt-6.1-sol", "claude-opus-5-5"), ("october fresh 6.1-sol+fable-5-1", "oct-fresh", "gpt-6.1-sol", "claude-fable-5-1"),
       ("october h106 6.1-sol+opus", "oct-hard106", "gpt-6.1-sol", "claude-opus-5-5"), ("october h106 6.1-sol+fable-5-1", "oct-hard106", "gpt-6.1-sol", "claude-fable-5-1"),
       ("october strat 6.1-sol+opus", "oct-strat", "gpt-6.1-sol", "claude-opus-5-5"), ("october strat 6.1-sol+fable-5-1", "oct-strat", "gpt-6.1-sol", "claude-fable-5-1")]
ea = Engine(); mp = []
for name, w, a, b_ in ANC:
    M = T[w]; la, da = M[a]; lb, db = M[b_]
    ids = sorted(set(da) | set(db))
    for bn, f in {"everything": lambda i: True, "h106": lambda i: "fresh" not in w and i in HARD, "Q1 (without 106)": lambda i: "fresh" not in w and band(i) == "Q1", "Q2-3": lambda i: "fresh" not in w and band(i) == "Q23", "Q4-5": lambda i: "fresh" not in w and band(i) == "Q45"}.items():
        ib = [i for i in ids if f(i)]
        if not ib: continue
        r = ea.add(w, bn, a, la, da, b_, lb, db, ib, released=a)
        mp.append((name, bn))
ea.freeze(); Ca = ea.counts()
rng = np.random.default_rng(SEED + 21); bs = [[] for _ in mp]
for b in range(2000):
    C = ea.counts(boot_q(ea, rng))
    for r in range(len(mp)):
        with np.errstate(invalid="ignore", divide="ignore"):
            bs[r].append((C["open"][r] / C["nall"][r], C["rok_o"][r] / C["rres_o"][r], C["rok_o"][r] / C["rres_o"][r] - C["rok"][r] / C["rres"][r]))
log("\n== Anchor pairs; the first model is released ==")
ar = []
for r, (name, bn) in enumerate(mp):
    x = np.array(bs[r]); cov = Ca["open"][r] / Ca["nall"][r]; k = Ca["rok_o"][r]; n = Ca["rres_o"][r]; a = Ca["rok"][r] / Ca["rres"][r] if Ca["rres"][r] else np.nan
    d = k / n - a if n else np.nan; ci = pct(x[:, 2])
    log(f"{name} | {bn} | open_n {int(Ca['open'][r])}/{int(Ca['nall'][r])} = {cov:.3f} | {fmtp(int(k), int(n))} | solo {int(Ca['rok'][r])}/{int(Ca['rres'][r])} = {a:.3f} | Δ {d:+.3f} [{ci[0]:+.3f};{ci[1]:+.3f}] | catch. {int(Ca['rerr_c'][r])}/{int(Ca['rerr'][r])} | floor80 {int(Ca['fl80'][r])} | CF {int(Ca['cf'][r])}/{int(Ca['conf'][r])}->{int(Ca['cf_o'][r])}/{int(Ca['conf_o'][r])}")
    ar.append(dict(pair=name, difficulty=bn, open=int(Ca["open"][r]), questions=int(Ca["nall"][r]), K=int(k), O=int(n), wilson_lo=wilson(k, n)[1], wilson_hi=wilson(k, n)[2], solo_correct=int(Ca["rok"][r]), solo_resolved=int(Ca["rres"][r]), d_rel=d, d_lo=ci[0], d_hi=ci[1], caught=int(Ca["rerr_c"][r]), errors=int(Ca["rerr"][r]), floor80=int(Ca["fl80"][r])))
write_csv("02_anchor_pairs.csv", ar)

# Product grader (sensitivity): frozen engine versus grade_product.match
log("\n== Product facts: grader sensitivity. Engine cf versus match() of grade_product.py ==")
import importlib.util, re, unicodedata
def pn(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\b(the|a|an|inc|incorporated|corporation|corp|company|co|ltd|limited|llc|gmbh|ag|sa)\b", " ", s)
    s = re.sub(r"[^\w\s]", " ", s); return re.sub(r"\s+", " ", s).strip()
def pmatch(ans, gold):   # verbatim from grade_product.py
    na, ng = pn(ans), pn(gold)
    if not na or not ng: return False
    if na == ng: return True
    if len(ng) >= 4 and (ng in na or na in ng): return True
    if re.fullmatch(r"[\d\s]+", ng): return set(re.findall(r"\d+", ng)) == set(re.findall(r"\d+", na))
    ta, tb = set(na.split()), set(ng.split())
    return len(ta & tb) >= 1 and len(tb) <= 3 and tb <= ta
Tp = load_all(grader=pmatch)["product"]
ep = Engine()
for (m1_, (l1, d1)), (m2_, (l2, d2)) in itertools.combinations(sorted(Tp.items()), 2):
    if l1 != l2: ep.add("product", "product", m1_, l1, d1, m2_, l2, d2, sorted(set(d1) | set(d2)), min_n=5)
ep.freeze(); Cp = ep.counts()
for name, C_, E_ in (("cf", C0, None), ("match", Cp, ep)):
    if E_ is None:
        ix = [j for j, c in enumerate(cells) if c["src"] == "product"]
    else: ix = list(range(len(ep.cells)))
    s = {k: C_[k][ix].sum() for k in KEYS}
    log(f"{name}: pairs {len(ix)} coverage {s['open']/s['nall']:.3f} PPV {s['rok_o']/s['rres_o']:.3f} ({int(s['rok_o'])}/{int(s['rres_o'])}) accuracy {s['rok']/s['rres']:.3f} unresolvable {1-s['rres']/s['nall']:.3f}")
xa = Cp["c1"] / Cp["n"]; xb = Cp["c2"] / Cp["n"]; oo = Cp["obc"] + Cp["obw"]; kk = oo >= 20
pm = predict(FROZEN, xa[kk], xb[kk], np.zeros(kk.sum(), bool), "model")["ppv"]; obs = Cp["obc"][kk] / oo[kk]
log(f"formula on product, grader match: cells {kk.sum()} MAE {np.mean(np.abs(pm-obs)):.3f} best {np.mean(np.abs(np.maximum(xa[kk],xb[kk])-obs)):.3f} shift {np.mean(pm-obs):+.3f}")
log("\nDone.")
