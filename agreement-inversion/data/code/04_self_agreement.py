#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 4. Self-agreement of one model versus two labs at equal coverage. Variation arm only (august, t = 0,7, 3 samples, 100 questions).
There are no other repeats: Claude in the arm; the october waves are a single run.
The answer of model is released M. Self-agreement: sample s versus sample t of the same model. Two labs: sample s models M versus sample s models N.
Both conditions: 2 calls, one temperature. The point is averaged over samples. Equal coverage: the wider gate is thinned by min(conf) to the coverage of the narrower ones."""
import sys, os, glob
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
log = Log("04_self_agreement.txt")
SUB = json.load(open(os.path.join(META, "variance_subsample_100.json")))["orig_idx"]; SUBS = set(SUB)
LAB = {"deepseek-v4-pro": "deepseek", "ernie-4.5-vl-424b-a47b": "baidu", "gemini-3.1-pro-preview": "google", "glm-5.2": "zhipu", "gpt-5.6-sol": "openai", "grok-4.5": "xai", "kimi-k3": "moonshot", "mistral-medium-3.5": "mistral", "qwen-max": "alibaba"}
D = {}; CH = {}
for p in sorted(glob.glob(os.path.join(RES, "variance_arm_*_2026-08-06.jsonl"))):
    m = os.path.basename(p)[len("variance_arm_"):-len("_2026-08-06.jsonl")]
    rec = {}
    for r in jl(p):
        if r.get("answer") and r["orig_idx"] in SUBS and r.get("conf") is not None:
            a = r["answer"]; ref = cf.is_refusal(a)
            rec[(r["orig_idx"], r["sample_idx"])] = (a, False if ref else grade_cached(a, r["gold"])[0], ref, r["conf"])
            CH.setdefault(m, set()).add(r.get("channel"))
    D[m] = rec
log("arms and channels:", {m: sorted(map(str, CH[m])) for m in D})
for m in D: log(m, "records", len(D[m]), "questions with all 3:", sum(1 for i in SUB if all((i, s) in D[m] for s in range(3))))
Q = {i: k for k, i in enumerate(SUB)}; nq = len(SUB); S3 = (0, 1, 2)

def row_counts(M, N=None, thin=None):
    """Returns arrays by question: n (usable comparisons), open, res_o, ok_o. N=None -> self_consistency.
    thin: collection (i, s, t), kept after thinning."""
    a = np.zeros((4, nq))
    dm = D[M]; dn = D[N] if N else None
    for i in SUB:
        for s in S3:
            if (i, s) not in dm: continue
            x, kx, rx, fx = dm[(i, s)]
            others = [(t, dm.get((i, t))) for t in S3 if t != s] if N is None else [(s, dn.get((i, s)))]
            for t, y in others:
                if y is None: continue
                a[0, Q[i]] += 1
                if open_gate(x, rx, y[0], y[2]) and (thin is None or (i, s, t) in thin):
                    a[1, Q[i]] += 1
                    if kx is not None:
                        a[2, Q[i]] += 1; a[3, Q[i]] += kx
    return a

def rates(a, w=None):
    w = np.ones(nq) if w is None else w
    n, o, r, k = (a * w).sum(axis=1)
    return (o / n if n else np.nan, k / r if r else np.nan, k, r, o, n)

def thinned(M, N, target_cov):
    """Self_consistency M to coverage target_cov: keep the comparisons with the largest min(conf)."""
    dm = D[M]; items = []
    for i in SUB:
        for s in S3:
            if (i, s) not in dm: continue
            x, kx, rx, fx = dm[(i, s)]
            for t in S3:
                if t == s or (i, t) not in dm: continue
                y = dm[(i, t)]
                if open_gate(x, rx, y[0], y[2]): items.append((min(fx, y[3]), i, s, t))
    n_tot = sum(1 for i in SUB for s in S3 if (i, s) in dm for t in S3 if t != s and (i, t) in dm)
    r = np.random.default_rng(SEED + 40); items.sort(key=lambda z: (-z[0], r.random()))
    return {(i, s, t) for _, i, s, t in items[:int(round(target_cov * n_tot))]}

SELF = {m: row_counts(m) for m in D}
CROSS = {(m, n): row_counts(m, n) for m in D for n in D if m != n}
THIN = {}; WIDER = {}
for (m, n), a in CROSS.items():
    c, *_ = rates(a); sc = rates(SELF[m])[0]
    if sc >= c: THIN[(m, n)] = row_counts(m, None, thinned(m, n, c)); WIDER[(m, n)] = "self"
    else: THIN[(m, n)] = SELF[m]; WIDER[(m, n)] = "cross"
log("\nself-agreement is wider more often:", sum(v == "self" for v in WIDER.values()), "of", len(WIDER), "pairs M,N (when cross is wider there is no thinning, compared with self-agreement as is)")

rows = []
log("\nModel M | acc. of all samples | self-agreement: coverage, PPV (K/O) | best partner by PPV | cross on average: coverage, PPV | self-agreement thinned to cross coverage: PPV | cross minus self at equal coverage")
ALLOK = {}
for m in sorted(D):
    sc, sp, sk, sr, so, sn = rates(SELF[m])
    cs = [rates(CROSS[(m, n)]) for n in D if n != m]
    tot = np.sum([CROSS[(m, n)] for n in D if n != m], axis=0); cc, cp, ck, cr, co, cn = rates(tot)
    tht = np.sum([THIN[(m, n)] for n in D if n != m], axis=0); tp = tht[3].sum() / max(tht[2].sum(), 1)
    acc = np.mean([v[1] for k, v in D[m].items() if v[1] is not None]); dq = cp - tp
    bestn = max((n for n in D if n != m), key=lambda n: rates(CROSS[(m, n)])[1] if rates(CROSS[(m, n)])[3] >= 10 else -1)
    bs = rates(CROSS[(m, bestn)])
    log(f"{m:24s} | {acc:.3f} | {sc:.3f}, {sp:.3f} ({int(sk)}/{int(sr)}) | {bestn} {bs[0]:.3f}, {bs[1]:.3f} | {cc:.3f}, {cp:.3f} ({int(ck)}/{int(cr)}) | {tp:.3f} | {dq:+.3f}")
    rows.append(dict(model=m, accuracy=float(acc), self_coverage=sc, self_ppv=sp, self_K=int(sk), self_O=int(sr), cross_coverage=cc, cross_ppv=cp, cross_K=int(ck), cross_O=int(cr), self_thinned_ppv=tp, cross_minus_self_eq=dq, best_partner=bestn, best_coverage=bs[0], best_ppv=bs[1]))
write_csv("04_self_agreement_by_model.csv", rows)

# Pool over all M: question x model
ML = sorted(D); rng = np.random.default_rng(SEED + 41); RS = defaultdict(list)
def pool(wq, wm):
    sa = sum(SELF[m] * wm[m] * (sum(wm[n] for n in ML if n != m)) for m in ML)
    ca = sum(CROSS[(m, n)] * wm[m] * wm[n] for m in ML for n in ML if m != n)
    ta = sum(THIN[(m, n)] * wm[m] * wm[n] for m in ML for n in ML if m != n)
    return rates(sa, wq), rates(ca, wq), rates(ta, wq)
one = {m: 1.0 for m in ML}
ps, pc, pt_ = pool(np.ones(nq), one)
for b in range(B):
    wq = rng.multinomial(nq, np.ones(nq) / nq).astype(float); c = rng.multinomial(len(ML), np.ones(len(ML)) / len(ML)); wm = {m: float(v) for m, v in zip(ML, c)}
    s_, c_, t_ = pool(wq, wm)
    RS["sc"].append(s_[0]); RS["sp"].append(s_[1]); RS["cc"].append(c_[0]); RS["cp"].append(c_[1]); RS["tp"].append(t_[1]); RS["dpt"].append(c_[1] - t_[1]); RS["dcov"].append(c_[0] - s_[0]); RS["dp"].append(c_[1] - s_[1])
    # question only
    s2, c2, t2 = pool(wq, one); RS["dpt_q"].append(c2[1] - t2[1])
ci = {k: pct(v) for k, v in RS.items()}
log("\n== Pool of 9 models, 2 calls per gate, t=0,7, 100 questions (20 per quintile) ==")
log(f"self-agreement: coverage {ps[0]:.3f} [{ci['sc'][0]:.3f};{ci['sc'][1]:.3f}], PPV {ps[1]:.3f} [{ci['sp'][0]:.3f};{ci['sp'][1]:.3f}]")
log(f"two labs: coverage {pc[0]:.3f} [{ci['cc'][0]:.3f};{ci['cc'][1]:.3f}], PPV {pc[1]:.3f} [{ci['cp'][0]:.3f};{ci['cp'][1]:.3f}]")
log(f"self-agreement at cross coverage: PPV {pt_[1]:.3f} [{ci['tp'][0]:.3f};{ci['tp'][1]:.3f}]")
log(f"difference PPV cross minus self (as is): {pc[1]-ps[1]:+.3f} [{ci['dp'][0]:+.3f};{ci['dp'][1]:+.3f}]")
log(f"difference PPV cross minus self at equal coverage: {pc[1]-pt_[1]:+.3f} question x model [{ci['dpt'][0]:+.3f};{ci['dpt'][1]:+.3f}], question only [{ci['dpt_q'][0]:+.3f};{ci['dpt_q'][1]:+.3f}]")

# Recall: share of errors of M, that the gate does not release
def recall(M, N=None, thin=None):
    dm = D[M]; err = caught = 0
    for i in SUB:
        for s in S3:
            if (i, s) not in dm: continue
            x, kx, rx, _ = dm[(i, s)]
            if kx is not False: continue
            others = [(t, dm.get((i, t))) for t in S3 if t != s] if N is None else [(s, D[N].get((i, s)))]
            for t, y in others:
                if y is None: continue
                err += 1
                op = open_gate(x, rx, y[0], y[2]) and (thin is None or (i, s, t) in thin)
                caught += not op
    return caught, err
tc = te = sc2 = se = 0
for (m, n) in CROSS:
    c, e = recall(m, n); tc += c; te += e
for m in D:
    c, e = recall(m); sc2 += c; se += e
log(f"errors caught M: two labs {tc}/{te} = {tc/te:.3f}; self_consistency {sc2}/{se} = {sc2/se:.3f} (coverages differ, compare only together with coverage)")

# 3 calls: M 3 samples unanimous versus M+N+K unanimously
def tri_self(m):
    a = np.zeros((4, nq)); dm = D[m]
    for i in SUB:
        for s in S3:
            if not all((i, t) in dm for t in S3): continue
            xs = [dm[(i, t)] for t in S3]; a[0, Q[i]] += 1
            if all(open_gate(xs[u][0], xs[u][2], xs[v][0], xs[v][2]) for u, v in ((0, 1), (0, 2), (1, 2))):
                a[1, Q[i]] += 1
                if xs[s][1] is not None: a[2, Q[i]] += 1; a[3, Q[i]] += xs[s][1]
    return a
def tri_cross(m, n, k):
    a = np.zeros((4, nq))
    for i in SUB:
        for s in S3:
            xs = [D[z].get((i, s)) for z in (m, n, k)]
            if any(x is None for x in xs): continue
            a[0, Q[i]] += 1
            if all(open_gate(xs[u][0], xs[u][2], xs[v][0], xs[v][2]) for u, v in ((0, 1), (0, 2), (1, 2))):
                a[1, Q[i]] += 1
                if xs[0][1] is not None: a[2, Q[i]] += 1; a[3, Q[i]] += xs[0][1]
    return a
s3 = sum(tri_self(m) for m in D); c3 = sum(tri_cross(m, n, k) for m in D for n in D for k in D if len({m, n, k}) == 3)
log(f"3 calls: self-agreement 3/3 coverage {rates(s3)[0]:.3f} PPV {rates(s3)[1]:.3f}; three labs coverage {rates(c3)[0]:.3f} PPV {rates(c3)[1]:.3f}")

# Slice: only the top models of this arm (those more accurate than 40% on these questions)
top = [r["model"] for r in rows if r["accuracy"] >= 0.4]
log("\nTop by accuracy in the arm (>=40%):", top)
for m in top:
    for n in top:
        if m < n:
            a = rates(CROSS[(m, n)]); b = rates(CROSS[(n, m)])
            log(f"  {m}+{n}: coverage {a[0]:.3f}, PPV {a[1]:.3f} (release {m}); {b[1]:.3f} (release {n})")
log("\nDone. Limits: 100 questions, 20 per quintile, t=0,7; GPT here via API at effort none, Claude not in the arm.")
