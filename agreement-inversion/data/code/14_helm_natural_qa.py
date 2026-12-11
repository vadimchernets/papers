#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""External check on third-party data: HELM Lite, NaturalQuestions closed-book (1000 questions, open short answer, 94 models, versions v1.0.0-v1.13.0).
The data are downloaded by fetch_external_data.py into data/external/helm/ (answer JSON only, no HELM code is run). No model calls.
The formula constants are frozen, nothing is fitted. The equivalence engine and grader are the same as in cf_moat_analysis. Several references per question: correct if at least one matched.
parts: A. formula versus the best model and independent errors; B. agreement accuracy versus pair accuracy, old and new models; C. same-lab partner versus another lab for one released model, matched by partner accuracy and by coverage."""
import sys, os, glob
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
B = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
log = Log("14_helm_natural_qa.txt")
DD = os.path.join(EXT, "helm")
LAB = {"01-ai": "01ai", "AlephAlpha": "aleph", "ai21": "ai21", "anthropic": "anthropic", "cohere": "cohere", "google": "google", "meta": "meta", "mistralai": "mistral", "openai": "openai", "tiiuae": "tii", "writer": "writer", "microsoft": "microsoft", "allenai": "allenai", "qwen": "alibaba", "databricks": "databricks", "deepseek-ai": "deepseek", "snowflake": "snowflake", "nvidia": "nvidia", "upstage": "upstage", "amazon": "amazon"}
gold = {}; M = {}; VER = {}
for d in sorted(glob.glob(DD + "/*/")):
    m = os.path.basename(d.rstrip("/")); 
    lab = LAB[m.split("_")[0]]
    if not gold:
        for x in json.load(open(d + "instances.json")):
            gold[x["id"]] = [r["output"]["text"] for r in x["references"] if "correct" in r["tags"]]
    rec = {}
    for p in json.load(open(d + "display_predictions.json")):
        i = p["instance_id"]; a = (p["predicted_text"] or "").strip().split("\n")[0].strip()
        if i not in gold or not a: continue
        if cf.is_refusal(a): rec[i] = (a, False, True); continue
        gs = [grade_cached(a, g)[0] for g in gold[i]]
        k = True if any(v is True for v in gs) else (None if any(v is None for v in gs) else False)
        rec[i] = (a, k, False)
    M[m] = (lab, rec); VER[m] = tuple(int(x) for x in open(d + "version.txt").read().split("."))
ML = sorted(M); Q = sorted(gold); qx = {i: k for k, i in enumerate(Q)}; nq = len(Q); nm = len(ML)
log(f"models {nm}, labs {len({M[m][0] for m in ML})}, questions {nq}")
ok = np.zeros((nm, nq), bool); res = np.zeros((nm, nq), bool); ans = np.zeros((nm, nq), bool)
for j, m in enumerate(ML):
    for i, v in M[m][1].items():
        q = qx[i]; ans[j, q] = True; res[j, q] = v[1] is not None; ok[j, q] = v[1] is True
acc = [ok[j].sum() / max(res[j].sum(), 1) for j in range(nm)]
log("accuracy: min %.3f, median %.3f, max %.3f; best %s" % (min(acc), float(np.median(acc)), max(acc), ML[int(np.argmax(acc))]))
log("share of unresolvable grades (all models): %.3f" % (1 - res.sum() / max(ans.sum(), 1)))
# gate
PA = [(a, b_) for a in range(nm) for b_ in range(a + 1, nm)]
op = np.zeros((len(PA), nq), bool)
for r, (a, b_) in enumerate(PA):
    da, db = M[ML[a]][1], M[ML[b_]][1]
    for i in da:
        if i in db and open_gate(da[i][0], da[i][2], db[i][0], db[i][2]): op[r, qx[i]] = True
log("gates computed, pairs", len(PA))
same = np.array([M[ML[a]][0] == M[ML[b_]][0] for a, b_ in PA])
ia = np.array([a for a, _ in PA]); ib = np.array([b_ for _, b_ in PA])
def cell_stats(w=None):
    w = np.ones(nq) if w is None else w
    both = res[ia] & res[ib]; n = both.dot(w); c1 = (both & ok[ia]).dot(w); c2 = (both & ok[ib]).dot(w)
    bc = (ok[ia] & ok[ib]); bw = both & ~ok[ia] & ~ok[ib]
    obc = (bc & op).dot(w); obw = (bw & op).dot(w)
    return dict(n=n, a1=c1 / np.maximum(n, 1e-9), a2=c2 / np.maximum(n, 1e-9), obc=obc, obw=obw, bw=bw.dot(w), bc=bc.dot(w))
S0 = cell_stats()
use = (~same) & ((S0["obc"] + S0["obw"]) >= 20)
log(f"cell-pairs of different labs in total {(~same).sum()}, with >= 20 open solved {use.sum()}")
def maes(S, cw=None):
    u = use & ((S["obc"] + S["obw"]) > 0)
    cw = np.ones(len(PA)) if cw is None else cw
    obs = S["obc"][u] / (S["obc"][u] + S["obw"][u]); a1, a2 = S["a1"][u], S["a2"][u]; f = np.zeros(u.sum(), bool); w = cw[u]
    pf = predict(FROZEN, a1, a2, f)["ppv"]; pi = predict(FROZEN, a1, a2, f, mode="indep")["ppv"]; pb = np.maximum(a1, a2)
    wm = lambda e: float((e * w).sum() / w.sum())
    ok_ = ~np.isnan(pf)
    return dict(f=wm(np.nan_to_num(np.abs(pf - obs))), i=wm(np.nan_to_num(np.abs(pi - obs))), b=wm(np.abs(pb - obs)), sf=wm(np.nan_to_num(pf - obs)), si=wm(np.nan_to_num(pi - obs)))
m0 = maes(S0)
rng = np.random.default_rng(SEED + 140); D = defaultdict(list)
for b in range(B):
    wq = rng.multinomial(nq, np.ones(nq) / nq).astype(float); wm_ = rng.multinomial(nm, np.ones(nm) / nm).astype(float)
    cw = wm_[ia] * wm_[ib]
    if cw[use].sum() == 0: continue
    x = maes(cell_stats(wq), cw)
    D["f"].append(x["f"]); D["di"].append(x["f"] - x["i"]); D["db"].append(x["f"] - x["b"])
    if b % 100 == 0: print(b, flush=True)
ci = {k: pct(v) for k, v in D.items()}
log("\n== A. Formula with frozen constants, MAE forecast PPV, cells >= 20 open; interval over question x model ==")
log(f"formula {m0['f']:.3f} [{ci['f'][0]:.3f};{ci['f'][1]:.3f}] | independent {m0['i']:.3f} | best {m0['b']:.3f} | diff. vs indep. {m0['f']-m0['i']:+.3f} [{ci['di'][0]:+.3f};{ci['di'][1]:+.3f}] | diff. vs best {m0['f']-m0['b']:+.3f} [{ci['db'][0]:+.3f};{ci['db'][1]:+.3f}] | mean formula shift (pred. minus obs.) {m0['sf']:+.3f}, independents {m0['si']:+.3f}")
obs = S0["obc"][use] / (S0["obc"][use] + S0["obw"][use]); g = np.sqrt(S0["a1"][use] * S0["a2"][use]); from scipy.stats import spearmanr
sp = spearmanr(g, obs).correlation
log(f"Spearman(g, PPV) over cells {sp:+.3f} (cells are dependent, p not reported); cells with PPV < 0,5: {(obs<.5).sum()} of {len(obs)}")
a1, a2 = S0["a1"][use], S0["a2"][use]; lb = (a1 + a2 - 1) / np.maximum(a1 + a2 - 1 + 1 - np.maximum(a1, a2), 1e-9); lb = np.where(a1 + a2 > 1, lb, 0)
log(f"lower bound (a1+a2-1)/(a1+a2-1+1-max a): violated at eta=1 in {(obs < lb - 1e-9).sum()} of {len(obs)}")
# B: curve
log("\n== B. PPV by bin g, versions v1.0-1.2 (models from 2023 to early 2024) and v1.3+ (2024-2025); cells of different labs ==")
rows = []
newer = np.array([VER[ML[a]] >= (1, 3, 0) and VER[ML[b_]] >= (1, 3, 0) for a, b_ in PA]); older = np.array([VER[ML[a]] < (1, 3, 0) and VER[ML[b_]] < (1, 3, 0) for a, b_ in PA])
ga = np.sqrt(S0["a1"] * S0["a2"])
for lo_, hi_ in ((0, .1), (.1, .2), (.2, .3), (.3, .4), (.4, .5), (.5, .6), (.6, .7), (.7, 1.01)):
    b0 = (~same) & (ga >= lo_) & (ga < hi_)
    def pp(mask):
        k = S0["obc"][mask].sum(); w = S0["obw"][mask].sum(); return (k, k + w, k / (k + w) if k + w else float("nan"), int(mask.sum()))
    o, n = pp(b0 & older), pp(b0 & newer); f = predict(FROZEN, np.array([(lo_ + min(hi_, 1)) / 2]), np.array([(lo_ + min(hi_, 1)) / 2]), np.array([False]))["ppv"][0]
    log(f"g [{lo_:.1f},{hi_:.1f}): older {int(o[0])}/{int(o[1])}={o[2]:.3f} (pairs {o[3]}) | newer {int(n[0])}/{int(n[1])}={n[2]:.3f} (pairs {n[3]}) | formula at midpoint {f:.3f}")
    rows.append(dict(g_lo=lo_, g_hi=hi_, old_K=int(o[0]), old_N=int(o[1]), old_ppv=o[2], old_pairs=o[3], new_K=int(n[0]), new_N=int(n[1]), new_ppv=n[2], new_pairs=n[3], formula=float(f)))
write_csv("14_helm_curve.csv", rows)
# C: same lab versus other lab at one release
log("\n== C. Release R; partner from the same lab P versus partner from a different lab C at |a_C - a_P| <= 0,03 (and separately also |cov_C - cov_P| <= 0,03). Difference: same minus other ==")
pid = {}
for r, (a, b_) in enumerate(PA): pid[(a, b_)] = r; pid[(b_, a)] = r
acc0 = np.array([ok[j].sum() / max(res[j].sum(), 1) for j in range(nm)])
def pair_tab(w):
    o = op.dot(w) / w.sum()
    return o
cov0 = pair_tab(np.ones(nq))
T1 = []; T2 = []
for R in range(nm):
    for P in range(nm):
        if P == R or M[ML[P]][0] != M[ML[R]][0]: continue
        for C_ in range(nm):
            if C_ == R or M[ML[C_]][0] == M[ML[R]][0] or abs(acc0[C_] - acc0[P]) > .03: continue
            T1.append((R, P, C_))
            if abs(cov0[pid[(R, C_)]] - cov0[pid[(R, P)]]) <= .03: T2.append((R, P, C_))
log(f"triples: matched on partner accuracy {len(T1)}, and also on coverage {len(T2)}; released models {len({t[0] for t in T1})}, {len({t[0] for t in T2})}")
errR = res & ~ok
def trip(TT, wq, wr):
    R = np.array([t[0] for t in TT]); P = np.array([pid[(t[0], t[1])] for t in TT]); C_ = np.array([pid[(t[0], t[2])] for t in TT])
    # unique directed pairs
    def st(rows_, rel):
        key = rows_ * nm + rel; uq, inv = np.unique(key, return_inverse=True); ro = uq // nm; re = uq % nm
        O = op[ro]; E = errR[re]; K = ok[re]; RR = res[re]
        e = E.dot(wq); ec = (E & ~O).dot(wq); oo = O.dot(wq); ko = (K & O).dot(wq); ro_ = (RR & O).dot(wq)
        caught = ec / np.maximum(e, 1e-9); cov = oo / wq.sum(); ppv = ko / np.maximum(ro_, 1e-9)
        return caught[inv], cov[inv], ppv[inv], (ro_[inv] > 0) & (e[inv] > 0)
    a = st(P, R); c = st(C_, R); w = wr[R] * (a[3] & c[3])
    f = lambda x, y: float(((x - y) * w).sum() / w.sum())
    return f(a[0], c[0]), f(a[1], c[1]), f(a[2], c[2]), float((a[0] * w).sum() / w.sum()), float((c[0] * w).sum() / w.sum()), float((a[2] * w).sum() / w.sum()), float((c[2] * w).sum() / w.sum()), float((a[1] * w).sum() / w.sum()), float((c[1] * w).sum() / w.sum())
out = []
for nm_, TT in (("partner accuracy matches", T1), ("partner accuracy and coverage match", T2)):
    if not TT: continue
    p0 = trip(TT, np.ones(nq), np.ones(nm)); rg = np.random.default_rng(SEED + 141); R_ = []
    for b in range(min(B, 500)):
        wq = rg.multinomial(nq, np.ones(nq) / nq).astype(float); wr = rg.multinomial(nm, np.ones(nm) / nm).astype(float)
        if wr[[t[0] for t in TT]].sum() == 0: continue
        R_.append(trip(TT, wq, wr)[:3])
    R_ = np.array(R_); c = [pct(R_[:, k]) for k in range(3)]
    log(f"{nm_}: caught same {p0[3]:.3f}, other {p0[4]:.3f}, difference {100*p0[0]:+.1f} pp. [{100*c[0][0]:+.1f};{100*c[0][1]:+.1f}] | coverage same {p0[7]:.3f}, other {p0[8]:.3f}, difference {100*p0[1]:+.1f} [{100*c[1][0]:+.1f};{100*c[1][1]:+.1f}] | PPV same {p0[5]:.3f}, other {p0[6]:.3f}, difference {100*p0[2]:+.1f} [{100*c[2][0]:+.1f};{100*c[2][1]:+.1f}]")
    out.append(dict(matching=nm_, triples=len(TT), caught_same=p0[3], caught_other=p0[4], d_caught=p0[0], lo=c[0][0], hi=c[0][1], cov_same=p0[7], cov_other=p0[8], d_cov=p0[1], d_ppv=p0[2], d_ppv_lo=c[2][0], d_ppv_hi=c[2][1]))
write_csv("14_helm_same_other.csv", out)
# Without matching
ss = cell_stats()
log(f"\nwithout matching, pool: PPV different labs {ss['obc'][~same].sum()/(ss['obc'][~same].sum()+ss['obw'][~same].sum()):.3f}, same {ss['obc'][same].sum()/(ss['obc'][same].sum()+ss['obw'][same].sum()):.3f}; coverage {op[~same].mean():.3f} and {op[same].mean():.3f}; F/W {ss['obw'][~same].sum()/ss['bw'][~same].sum():.3f} and {ss['obw'][same].sum()/ss['bw'][same].sum():.3f}")
log("\nDone.")
