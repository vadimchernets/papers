#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 6. Echo index (normalized verbatim match of the answer with the reference) as a covariate: relation to the gap SimpleQA minus fresh.
A point = a model in a wave that has both SimpleQA, and fresh: august (4 models), october (5 models)."""
import sys, os, re
from itertools import permutations
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from scipy import stats

B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
log = Log("06_echo.txt"); T = load_all()
GOLD = {}
for p in sorted(os.listdir(RES)):
    if p.startswith("august_arm_gpt-5.6-sol") and p.endswith(".jsonl"):
        for r in jl(os.path.join(RES, p)): GOLD[r["orig_idx"]] = r["gold"]
FG = {}
for r in jl(os.path.join(RES, "fresh_set_gpt-5.6-sol_2026-08-06.jsonl")): FG[r["orig_idx"]] = r["gold"]
isnum = lambda g: bool(re.fullmatch(r"[\d\s.,-]+", g or "")) if False else (sum(ch.isdigit() for ch in (g or "")) >= len(g or "x") * 0.5)

def echo(d, gold, ids=None):
    I = [i for i in (ids if ids is not None else d) if i in d and i in gold]
    n = len(I); e = sum(cf.norm(d[i][0]) == cf.norm(gold[i]) for i in I)
    cor = [i for i in I if d[i][1] is True]; ec = sum(cf.norm(d[i][0]) == cf.norm(gold[i]) for i in cor)
    return e, n, ec, len(cor)
def acc(d, ids=None):
    I = [i for i in (ids if ids is not None else d) if i in d and d[i][1] is not None]
    return sum(d[i][1] for i in I) / len(I) if I else float("nan"), len(I)

PTS = [("august", m, "aug-flag11", "aug-fresh") for m in ("gpt-5.6-sol", "claude-fable-5", "deepseek-v4-pro", "kimi-k3")] + \
      [("october", m, "oct-strat", "oct-fresh") for m in ("gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "claude-opus-5-5", "claude-fable-5-1")]
rows = []
log("wave | model | channel SimpleQA / fresh | echo SimpleQA | echo among correct | echo of non-numeric references | accuracy SimpleQA without 106 | accuracy fresh | gap | echo fresh")
for wv, m, ws, wf in PTS:
    ds = T[ws][m][1]; df = T[wf][m][1]
    ids = [i for i in ds if i not in HARD]
    e, n, ec, nc = echo(ds, GOLD, ids); ef, nf, _, _ = echo(df, FG)
    idn = [i for i in ids if not isnum(GOLD.get(i, ""))]; en, nn, _, _ = echo(ds, GOLD, idn)
    a, an = acc(ds, ids); b, bn = acc(df)
    ch = "CLI / API" if m == "gpt-5.6-sol" else ("same")
    log(f"{wv} | {m} | {ch} | {e}/{n}={e/n:.3f} | {ec}/{nc}={ec/max(nc,1):.3f} | {en}/{nn}={en/max(nn,1):.3f} | {a:.3f} ({an}) | {b:.3f} ({bn}) | {a-b:+.3f} | {ef/nf:.3f}")
    rows.append(dict(wave=wv, model=m, channel=ch, echo=e / n, echo_among_correct=ec / max(nc, 1), echo_nonnum=en / max(nn, 1), acc_simpleqa=a, acc_fresh=b, gap=a - b, echo_fresh=ef / nf, search_possible=suspect(ws, m)))
write_csv("06_echo.csv", rows)

def perm_spearman(x, y):
    x = np.array(x); y = np.array(y); r = stats.spearmanr(x, y)[0]
    if len(x) <= 9:
        c = t = 0
        for p in permutations(range(len(x))):
            rr = stats.rankdata(y[list(p)]); t += 1
            c += abs(np.corrcoef(stats.rankdata(x), rr)[0, 1]) >= abs(r) - 1e-12
        return float(r), c / t
    return float(r), float("nan")
def show(name, S):
    x = [r["echo"] for r in S]; xc = [r["echo_among_correct"] for r in S]; y = [r["gap"] for r in S]
    r1, p1 = perm_spearman(x, y); r2, p2 = perm_spearman(xc, y)
    jk = [stats.spearmanr(np.delete(x, k), np.delete(y, k))[0] for k in range(len(x))]
    log(f"{name}: n={len(x)} Spearman(echo, gap)={r1:+.3f}, exact perm. p={p1:.3f}; without one model [{min(jk):+.3f};{max(jk):+.3f}] | Spearman(echo among correct, gap)={r2:+.3f}, p={p2:.3f}")
log("\n== Relation of echo to gap ==")
show("all 9 points", rows)
show("without gpt-5.6-sol (different channel: CLI in the wave, API on fresh)", [r for r in rows if r["model"] != "gpt-5.6-sol"])
show("only august", [r for r in rows if r["wave"] == "august"])
show("only october", [r for r in rows if r["wave"] == "october"])
show("only arms without possible search", [r for r in rows if not r["search_possible"]])

# Within a single model: echo as a link to survival on fresh is impossible (questions differ). Partial relation: echo and accuracy SimpleQA mechanically linked.
x = np.array([r["echo"] for r in rows]); a = np.array([r["acc_simpleqa"] for r in rows]); y = np.array([r["gap"] for r in rows])
log(f"\nSpearman(echo, accuracy SimpleQA) = {stats.spearmanr(x,a)[0]:+.3f}; Spearman(accuracy SimpleQA, gap) = {stats.spearmanr(a,y)[0]:+.3f}")
log("Partial by ranks (echo, gap | accuracy SimpleQA):", round(float(stats.spearmanr(stats.linregress(stats.rankdata(a), stats.rankdata(x)).slope * 0 + (stats.rankdata(x) - np.polyval(np.polyfit(stats.rankdata(a), stats.rankdata(x), 1), stats.rankdata(a))),
    stats.rankdata(y) - np.polyval(np.polyfit(stats.rankdata(a), stats.rankdata(y), 1), stats.rankdata(a)))[0]), 3))

# Echo as a covariate of the formula: residual PPV (LOLO) versus mean echo of the pair, flagship cells SimpleQA
p = os.path.join(TAB, "01_cells_out_of_sample.csv")
if os.path.exists(p):
    ec = {}
    for w, sp in (("aug-flag", T["aug-flag"]), ("oct-strat", T["oct-strat"]), ("oct-hard106", T["oct-hard106"])):
        for m, (l, d) in sp.items():
            e, n, _, _ = echo(d, GOLD); ec[(w, m)] = e / max(n, 1)
    R = [r for r in csv.DictReader(open(p)) if r["scheme"] == "LOLO" and r["src"] in ("aug-flag", "oct-strat", "oct-hard106")]
    seen = {}
    for r in R: seen.setdefault((r["src"], r["band"], r["m1"], r["m2"]), r)
    X = []; Y = []
    for (s, b_, a1_, a2_), r in seen.items():
        X.append((ec[(s, a1_)] + ec[(s, a2_)]) / 2); Y.append(float(r["ppv_obs"]) - float(r["ppv_model"]))
    log(f"\nResidual PPV (obs. minus LOLO-prediction) versus mean echo of the pair, {len(X)} flagship cells: Spearman {stats.spearmanr(X,Y)[0]:+.3f} (cells are dependent, p not reported); slope {np.polyfit(X,Y,1)[0]:+.3f} per unit of echo")
    # with control: bootstrap over models
    rng = np.random.default_rng(SEED + 60); ms = sorted({k[2] for k in seen} | {k[3] for k in seen}); keys = list(seen)
    sl = []
    for _ in range(2000):
        w = dict(zip(ms, rng.multinomial(len(ms), np.ones(len(ms)) / len(ms))))
        wt = np.array([w[k[2]] * w[k[3]] for k in keys], float)
        if (wt > 0).sum() < 5 or len(set(np.array(X)[wt > 0])) < 3: continue
        sl.append(np.polyfit(np.array(X)[wt > 0], np.array(Y)[wt > 0], 1, w=np.sqrt(wt[wt > 0]))[0])
    log(f"slope, 95% bootstrap over models: [{pct(sl)[0]:+.3f};{pct(sl)[1]:+.3f}]")
log("\nDone.")
