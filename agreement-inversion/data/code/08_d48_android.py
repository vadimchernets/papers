#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 8. d48 (which GPT release is needed) and the Android pair: numbers with intervals."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
log = Log("08_d48_android.txt"); T = load_all()
FIVE = ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "claude-opus-5-5", "claude-fable-5-1"]; SETS = ["fresh", "hard106", "strat"]
IDS = {s: sorted(set.intersection(*[set(i for i, v in T["oct-" + s][m][1].items()) for m in FIVE])) for s in SETS}
log("common questions:", {s: len(v) for s, v in IDS.items()}, "total", sum(len(v) for v in IDS.values()))
H2H = [("gpt-6.1-sol", "gpt-6-astra"), ("gpt-6-sol", "gpt-6-astra"), ("gpt-6.1-sol", "gpt-6-sol"), ("claude-opus-5-5", "claude-fable-5-1")]
rows = []; POOL = defaultdict(lambda: [0, 0, 0])
log("\n== Paired comparisons on those resolved by both; exact McNemar; difference of accuracies and bootstrap by question ==")
rng = np.random.default_rng(SEED + 80)
for a, b_ in H2H:
    allx = []
    for s in SETS:
        da, db = T["oct-" + s][a][1], T["oct-" + s][b_][1]; r = [i for i in IDS[s] if da[i][1] is not None and db[i][1] is not None]
        x = sum(1 for i in r if da[i][1] and not db[i][1]); y = sum(1 for i in r if db[i][1] and not da[i][1])
        POOL[(a, b_)][0] += x; POOL[(a, b_)][1] += y; POOL[(a, b_)][2] += len(r)
        allx += [(int(da[i][1]) - int(db[i][1])) for i in r]
        log(f"{s} {a} versus {b_}: n={len(r)}, only first {x}, only second {y}, p={mcnemar_p(x,y):.3f}, difference {100*(x-y)/len(r):+.1f} pp.")
        rows.append(dict(set=s, A=a, B=b_, n=len(r), only_A=x, only_B=y, p=mcnemar_p(x, y), difference=(x - y) / len(r)))
    x, y, n = POOL[(a, b_)]; arr = np.array(allx, float)
    bs = [arr[rng.integers(0, n, n)].mean() for _ in range(B)]; ci = pct(bs)
    log(f"  Pool {a} versus {b_}: n={n}, {x}:{y}, p={mcnemar_p(x,y):.3f}, difference {100*(x-y)/n:+.2f} pp. [{100*ci[0]:+.2f};{100*ci[1]:+.2f}]")
    rows.append(dict(set="all", A=a, B=b_, n=n, only_A=x, only_B=y, p=mcnemar_p(x, y), difference=(x - y) / n, lo=ci[0], hi=ci[1]))
write_csv("08_d48_paired.csv", rows, ["set", "A", "B", "n", "only_A", "only_B", "p", "difference", "lo", "hi"])

eng = Engine(); meta = []
PAIRS = [("gpt-6.1-sol", "claude-opus-5-5"), ("gpt-6.1-sol", "claude-fable-5-1"), ("gpt-6-astra", "claude-opus-5-5"), ("gpt-6-astra", "claude-fable-5-1"), ("gpt-6-sol", "claude-opus-5-5"), ("gpt-6-sol", "claude-fable-5-1")]
for s in SETS:
    M = T["oct-" + s]
    for g_, c in PAIRS:
        eng.add("oct-" + s, s, g_, M[g_][0], M[g_][1], c, M[c][0], M[c][1], IDS[s], released=g_); meta.append((s, g_, c))
M = T["oct-fresh"]
ids = sorted(set(M["kimi-k3"][1]) & set(M["gemini-3.8-flash"][1]))
eng.add("oct-fresh", "fresh", "kimi-k3", "moonshot", M["kimi-k3"][1], "gemini-3.8-flash", "google", M["gemini-3.8-flash"][1], ids, released="kimi-k3"); meta.append(("fresh", "kimi-k3", "gemini-3.8-flash"))
eng.add("oct-fresh", "fresh", "gemini-3.8-flash", "google", M["gemini-3.8-flash"][1], "kimi-k3", "moonshot", M["kimi-k3"][1], ids, released="gemini-3.8-flash"); meta.append(("fresh", "gemini-3.8-flash", "kimi-k3"))
eng.freeze(); C0 = eng.counts()
RW = [(m, [j]) for j, m in enumerate(meta)] + [(("all 3", g_, c), [j for j, m in enumerate(meta) if m[1] == g_ and m[2] == c and m[1] != "kimi-k3"]) for g_, c in PAIRS]
rng = np.random.default_rng(SEED + 81); W = [eng.counts(boot_q(eng, rng)) for _ in range(B)]
def S(C, r): return {k: C[k][r].sum() for k in KEYS}
def ci_of(r, fn):
    v = []
    for C in W:
        s_ = S(C, r); v.append(fn(s_))
    return pct(v)
ppv = lambda s: s["rok_o"] / s["rres_o"] if s["rres_o"] else np.nan
flg = lambda s: s["rerr_c"] / s["rerr"] if s["rerr"] else np.nan
cov = lambda s: s["open"] / s["nall"]
dr = lambda s: (s["rok_o"] / s["rres_o"] - s["rok"] / s["rres"]) if s["rres_o"] else np.nan
out = []
log("\n== Ladder of pairs on common questions; the first is released ==")
log("set | pair | coverage [95%] | PPV (K/O) [Wilson] | solo | Δ_rel [95%] | first's errors, not released [95%] | CF before_after | floor80 | matched both wrong")
for (s, g_, c), r in RW:
    x = S(C0, r); cc = ci_of(r, cov); cf_ = ci_of(r, flg); cd = ci_of(r, dr); w_ = wilson(x["rok_o"], x["rres_o"])
    log(f"{s} | {g_}+{c} | {cov(x):.3f} [{cc[0]:.3f};{cc[1]:.3f}] | {fmtp(int(x['rok_o']), int(x['rres_o']))} | {int(x['rok'])}/{int(x['rres'])}={x['rok']/x['rres']:.3f} | {dr(x):+.3f} [{cd[0]:+.3f};{cd[1]:+.3f}] | {int(x['rerr_c'])}/{int(x['rerr'])}={flg(x):.3f} [{cf_[0]:.3f};{cf_[1]:.3f}] | {int(x['cf'])}/{int(x['conf'])}->{int(x['cf_o'])}/{int(x['conf_o'])} | {int(x['fl80'])} | {int(x['fl_any'])}")
    out.append(dict(set=s, first=g_, second=c, open=int(x["open"]), questions=int(x["nall"]), cov_lo=cc[0], cov_hi=cc[1], K=int(x["rok_o"]), O=int(x["rres_o"]), ppv=ppv(x), w_lo=w_[1], w_hi=w_[2], solo_K=int(x["rok"]), solo_N=int(x["rres"]), d_rel=dr(x), d_lo=cd[0], d_hi=cd[1], caught=int(x["rerr_c"]), errors=int(x["rerr"]), catch_lo=cf_[0], catch_hi=cf_[1], cf_before=int(x["cf"]), conf_before=int(x["conf"]), cf_after=int(x["cf_o"]), conf_after=int(x["conf_o"]), floor80=int(x["fl80"]), both_wrong=int(x["fl_any"])))
write_csv("08_ladder_and_android.csv", out)

# Android versus the flagship pair on the same fresh questions: difference in coverage and PPV; lift open/closed
ix = {m: j for j, m in enumerate(meta)}
K = ix[("fresh", "kimi-k3", "gemini-3.8-flash")]; G = ix[("fresh", "gpt-6.1-sol", "claude-opus-5-5")]; F = ix[("fresh", "gpt-6.1-sol", "claude-fable-5-1")]
def lift(s):
    no = s["rres"] - s["rres_o"]; ok = s["rok"] - s["rok_o"]
    return (s["rok_o"] / s["rres_o"]) / (ok / no) if no > 0 and ok > 0 else np.nan
x = S(C0, [K]); log(f"\nAndroid: lift open/closed {lift(x):.2f}, 95% [{ci_of([K], lift)[0]:.2f};{ci_of([K], lift)[1]:.2f}]; coverage {cov(x):.3f}; accuracy Kimi {x['rok']/x['rres']:.3f}")
xg = S(C0, [ix[('fresh','gemini-3.8-flash','kimi-k3')]]); log(f"Android, releases Gemini: {fmtp(int(xg['rok_o']), int(xg['rres_o']))}; accuracy Gemini {xg['rok']/xg['rres']:.3f}")
for lab, j in (("6.1-sol+Opus", G), ("6.1-sol+Fable", F)):
    v1 = []; v2 = []
    for C in W:
        a = S(C, [K]); b_ = S(C, [j]); v1.append(ppv(a) - ppv(b_)); v2.append(cov(a) - cov(b_))
    a = S(C0, [K]); b_ = S(C0, [j]); c1 = pct(v1); c2 = pct(v2)
    log(f"Android minus {lab}: PPV {100*(ppv(a)-ppv(b_)):+.1f} pp. [{100*c1[0]:+.1f};{100*c1[1]:+.1f}]; coverage {100*(cov(a)-cov(b_)):+.1f} pp. [{100*c2[0]:+.1f};{100*c2[1]:+.1f}]")
# Formula on Android, constants frozen (the pair was part of the fit) and LOLO see 01
c1 = C0["c1"][K] / C0["n"][K]; c2 = C0["c2"][K] / C0["n"][K]
p = predict(FROZEN, np.array([c1]), np.array([c2]), np.array([False]))
log(f"formula for Android (a={c1:.2f},{c2:.2f}): coverage {p['cov'][0]:.3f}, PPV {p['ppv'][0]:.3f}")
log("\nDone. Arms Kimi CLI and agy: tools in these clients were not disabled (android_runner.py), the ban is only in the prompt.")
