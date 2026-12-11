#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second-lab variants: second lab without the release GPT and without GPT entirely.
Definitions and engine are the same as in 03_same_lab.py and 04_self_agreement.py; no model calls. 
A. Release Claude, partner Claude or GPT, october, 503 common questions.
B1. Without GPT, one wave: release Claude, partner Claude, kimi-k3 or gemini-3.8-flash, fresh 100.
B2. Without GPT, different dates: release of the october Claude on SimpleQA (strat and 106), partner of the second Claude or an august model of another lab.
B3. Without GPT, variance arm: self-agreement vs two labs, 8 models.
Anchor: release gpt-6.1-sol by the same calculation. Equal coverage: the wider gate is thinned by min(conf) down to the narrower one; ties at random, the range over 200 tie-breaks is shown."""
import sys, os, glob
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
log = Log("12_second_lab_variants.txt")
T = load_all(); QX = QIndex()
FIVE = ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "claude-opus-5-5", "claude-fable-5-1"]
SETS = ["fresh", "hard106", "strat"]
IDS = {s: sorted(set.intersection(*[set(T["oct-" + s][m][1]) for m in FIVE])) for s in SETS}

def items(rows):
    """rows: list (ns, release answers, partner answers, ids). Arrays by position: as in Engine.add."""
    q, op, res, ok, err, mc = [], [], [], [], [], []
    for ns, A, P, ids in rows:
        for i in ids:
            if i not in A or i not in P: continue
            xa, ka, ra, fa = A[i]; xb, kb, rb, fb = P[i]
            q.append(QX.get(ns, i)); op.append(open_gate(xa, ra, xb, rb)); res.append(ka is not None); ok.append(ka is True); err.append(ka is False); mc.append(min(fa, fb))
    return dict(q=np.array(q), op=np.array(op, bool), res=np.array(res, bool), ok=np.array(ok, bool), err=np.array(err, bool), mc=np.array(mc, float))

def stat(I, mask=None, w=None):
    m = I["op"] if mask is None else mask
    wt = np.ones(len(I["q"])) if w is None else w[I["q"]]
    n = wt.sum(); o = (wt * m).sum(); r = (wt * (m & I["res"])).sum(); k = (wt * (m & I["ok"])).sum()
    e = (wt * I["err"]).sum(); ec = (wt * (I["err"] & ~m)).sum(); rr = (wt * I["res"]).sum(); kk = (wt * I["ok"]).sum()
    return dict(cov=o / n if n else np.nan, ppv=k / r if r else np.nan, k=k, o_res=r, open=o, n=n, caught=ec / e if e else np.nan, ec=ec, e=e, acc=kk / rr if rr else np.nan, kk=kk, rr=rr)

def thin(I, target, seed):
    idx = np.where(I["op"])[0]; r = np.random.default_rng(seed)
    order = sorted(idx, key=lambda j: (-I["mc"][j], r.random()))
    m = np.zeros(len(I["q"]), bool); m[order[:target]] = True
    return m

def boot_w(rng):
    keys = QX.keys; ns = np.array([k[0] for k in keys]); w = np.zeros(len(keys))
    for s in np.unique(ns):
        idx = np.where(ns == s)[0]; w[idx] = rng.multinomial(len(idx), np.ones(len(idx)) / len(idx))
    return w

COMP = []  # (label, release, same-lab partner, other-lab partner, Is, Ic)
def add(tag, rel, same, cross, rs, rc):
    COMP.append(dict(tag=tag, rel=rel, same=same, cross=cross, S=items(rs), C=items(rc)))
def oct_rows(rel, partner, sets=SETS):
    return [("fr" if s == "fresh" else "sq", T["oct-" + s][rel][1], T["oct-" + s][partner][1], IDS[s]) for s in sets]

# Anchor and A
for rel, same, crosses, tag in (("gpt-6.1-sol", "gpt-6-astra", ["claude-opus-5-5", "claude-fable-5-1"], "anchor: release GPT"), ("gpt-6.1-sol", "gpt-6-sol", ["claude-opus-5-5", "claude-fable-5-1"], "anchor: release GPT"),
                                ("claude-fable-5-1", "claude-opus-5-5", ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol"], "A: release Claude"), ("claude-opus-5-5", "claude-fable-5-1", ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol"], "A: release Claude")):
    for c in crosses:
        add(tag + ", 503", rel, same, c, oct_rows(rel, same), oct_rows(rel, c))
        for s in SETS: add(tag + ", " + s, rel, same, c, oct_rows(rel, same, [s]), oct_rows(rel, c, [s]))
# B1: fresh, one wave
F = T["oct-fresh"]
for rel, same in (("claude-fable-5-1", "claude-opus-5-5"), ("claude-opus-5-5", "claude-fable-5-1")):
    ids = sorted(set(F[rel][1]) & set(F[same][1]) & set(F["kimi-k3"][1]) & set(F["gemini-3.8-flash"][1]))
    for c in ("kimi-k3", "gemini-3.8-flash"):
        add("B1: without GPT, fresh", rel, same, c, [("fr", F[rel][1], F[same][1], ids)], [("fr", F[rel][1], F[c][1], ids)])
# B2: different dates, SimpleQA
A11 = T["aug-flag11"]
for rel, same in (("claude-fable-5-1", "claude-opus-5-5"), ("claude-opus-5-5", "claude-fable-5-1")):
    for c in ("gemini-3.1-pro", "grok-4.5", "deepseek-v4-pro", "kimi-k3", "glm-5.2", "mistral-medium-3.5", "qwen-max"):
        Pc = A11[c][1]
        rs, rc = [], []
        for s in ("hard106", "strat"):
            ids = [i for i in IDS[s] if i in Pc]
            rs.append(("sq", T["oct-" + s][rel][1], T["oct-" + s][same][1], ids)); rc.append(("sq", T["oct-" + s][rel][1], Pc, ids))
        add("B2: without GPT, august partner", rel, same, c, rs, rc)

# reproduction check 03
chk = [c for c in COMP if c["rel"] == "claude-fable-5-1" and c["tag"] == "A: release Claude, 503"][0]; s0 = stat(chk["S"])
assert (int(s0["k"]), int(s0["o_res"]), int(s0["ec"]), int(s0["e"])) == (257, 298, 140, 181), s0
chk = [c for c in COMP if c["same"] == "gpt-6-astra" and c["cross"] == "claude-fable-5-1" and c["tag"].endswith("503")][0]
s0, s1 = stat(chk["S"]), stat(chk["C"]); assert (int(s0["ec"]), int(s1["ec"]), int(s1["e"])) == (2, 20, 29)
log("reproduction of 03_same_lab: 257/298, 140/181; 2/29, 20/29 matched")

rng = np.random.default_rng(SEED + 120); W = [boot_w(rng) for _ in range(B)]
out = []
log("\nlabel | release | same-lab partner vs other | questions | release accuracy | partner: accuracy | coverage same / other | PPV same / other | caught same / other | caught difference (same minus other) [95%] | difference PPV [95%] || equal coverage: open, caught same / other, difference [95%], range over tie-breaks, PPV same / other, difference [95%]")
for c in COMP:
    S, C_ = c["S"], c["C"]; a, b_ = stat(S), stat(C_)
    # equal coverage: the wider gate is thinned
    na, nb = int(a["open"]), int(b_["open"]); tgt = min(na, nb); wide = "same" if na > nb else ("other" if nb > na else "equal")
    def masks(seed):
        ms = thin(S, tgt, seed) if na > nb else S["op"]; mc = thin(C_, tgt, seed) if nb > na else C_["op"]
        return ms, mc
    ms, mc = masks(SEED + 121)
    ea, eb = stat(S, ms), stat(C_, mc)
    rngd = []
    for sd in range(200):
        x, y = masks(SEED + 1000 + sd); rngd.append(stat(S, x)["caught"] - stat(C_, y)["caught"])
    D = {k: [] for k in ("dc", "dp", "edc", "edp", "dcov")}
    for w in W:
        x, y = stat(S, None, w), stat(C_, None, w); ex, ey = stat(S, ms, w), stat(C_, mc, w)
        D["dc"].append(x["caught"] - y["caught"]); D["dp"].append(x["ppv"] - y["ppv"]); D["dcov"].append(x["cov"] - y["cov"]); D["edc"].append(ex["caught"] - ey["caught"]); D["edp"].append(ex["ppv"] - ey["ppv"])
    q = {k: pct(v) for k, v in D.items()}
    log(f"{c['tag']} | {c['rel']} | {c['same']} versus {c['cross']} | {int(a['n'])} | {int(a['kk'])}/{int(a['rr'])}={a['acc']:.3f} | coverage {a['cov']:.3f} / {b_['cov']:.3f} | PPV {int(a['k'])}/{int(a['o_res'])}={a['ppv']:.3f} / {int(b_['k'])}/{int(b_['o_res'])}={b_['ppv']:.3f} | caught {int(a['ec'])}/{int(a['e'])}={a['caught']:.3f} / {int(b_['ec'])}/{int(b_['e'])}={b_['caught']:.3f} | {a['caught']-b_['caught']:+.3f} [{q['dc'][0]:+.3f};{q['dc'][1]:+.3f}] | {a['ppv']-b_['ppv']:+.3f} [{q['dp'][0]:+.3f};{q['dp'][1]:+.3f}] || open {tgt} (thinned: {wide}), caught {int(ea['ec'])}/{int(ea['e'])}={ea['caught']:.3f} / {int(eb['ec'])}/{int(eb['e'])}={eb['caught']:.3f}, {ea['caught']-eb['caught']:+.3f} [{q['edc'][0]:+.3f};{q['edc'][1]:+.3f}], ties [{min(rngd):+.3f};{max(rngd):+.3f}], PPV {int(ea['k'])}/{int(ea['o_res'])}={ea['ppv']:.3f} / {int(eb['k'])}/{int(eb['o_res'])}={eb['ppv']:.3f}, {ea['ppv']-eb['ppv']:+.3f} [{q['edp'][0]:+.3f};{q['edp'][1]:+.3f}]")
    out.append(dict(label=c["tag"], release=c["rel"], same=c["same"], other=c["cross"], questions=int(a["n"]), solo_K=int(a["kk"]), solo_N=int(a["rr"]), cov_same=a["cov"], cov_other=b_["cov"], K_same=int(a["k"]), O_same=int(a["o_res"]), K_other=int(b_["k"]), O_other=int(b_["o_res"]),
                    caught_same=int(a["ec"]), caught_other=int(b_["ec"]), errors=int(a["e"]), d_caught=a["caught"] - b_["caught"], d_catch_lo=q["dc"][0], d_catch_hi=q["dc"][1], d_ppv=a["ppv"] - b_["ppv"], d_ppv_lo=q["dp"][0], d_ppv_hi=q["dp"][1], eq_open=tgt, thinned=wide, eq_caught_same=int(ea["ec"]), eq_caught_other=int(eb["ec"]), eq_d=ea["caught"] - eb["caught"], eq_d_lo=q["edc"][0], eq_d_hi=q["edc"][1], tiebreak_min=min(rngd), tiebreak_max=max(rngd), eq_d_ppv=ea["ppv"] - eb["ppv"], eq_d_ppv_lo=q["edp"][0], eq_d_ppv_hi=q["edp"][1]))
write_csv("12_second_lab_variants.csv", out)

# Pool B2 over all august partners
log("\n== B2, pool: seven august partners, equal weight, difference from the same-lab partner on the same questions ==")
for rel in ("claude-fable-5-1", "claude-opus-5-5"):
    cs = [c for c in COMP if c["tag"].startswith("B2") and c["rel"] == rel]
    def agg(w, eq):
        ss = [[], []]
        for c in cs:
            S, C_ = c["S"], c["C"]
            if eq:
                na, nb = int(stat(S)["open"]), int(stat(C_)["open"]); t = min(na, nb)
                x = stat(S, thin(S, t, SEED + 121) if na > nb else S["op"], w); y = stat(C_, thin(C_, t, SEED + 121) if nb > na else C_["op"], w)
            else: x, y = stat(S, None, w), stat(C_, None, w)
            ss[0].append((x["ec"], x["e"], x["k"], x["o_res"])); ss[1].append((y["ec"], y["e"], y["k"], y["o_res"]))
        return [np.sum(z, axis=0) for z in ss]
    for eq in (False, True):
        s_, c_ = agg(None, eq)
        ds, dp = [], []
        for w in W[:1000]:
            a1, a2 = agg(w, eq); ds.append(a1[0] / a1[1] - a2[0] / a2[1]); dp.append(a1[2] / a1[3] - a2[2] / a2[3])
        qs, qp = pct(ds), pct(dp)
        log(f"{rel} | {'equal coverage' if eq else 'as is'} | caught same {s_[0]/s_[1]:.3f}, other {c_[0]/c_[1]:.3f}, difference {s_[0]/s_[1]-c_[0]/c_[1]:+.3f} [{qs[0]:+.3f};{qs[1]:+.3f}] | PPV same {s_[2]/s_[3]:.3f}, other {c_[2]/c_[3]:.3f}, difference {s_[2]/s_[3]-c_[2]/c_[3]:+.3f} [{qp[0]:+.3f};{qp[1]:+.3f}]")

# Partner accuracies B2 and B1 on the comparison questions (context)
log("\n== Partner accuracy on the comparison questions ==")
for w, m in [("oct-strat", x) for x in FIVE] + [("oct-fresh", "kimi-k3"), ("oct-fresh", "gemini-3.8-flash")]:
    d = T[w][m][1]; r = [v[1] for v in d.values() if v[1] is not None]; log(f"{w} {m}: {sum(r)}/{len(r)}={sum(r)/len(r):.3f}")
idsq = set(IDS["strat"]) | set(IDS["hard106"])
for m in ("gemini-3.1-pro", "grok-4.5", "deepseek-v4-pro", "kimi-k3", "glm-5.2", "mistral-medium-3.5", "qwen-max"):
    d = A11[m][1]; r = [d[i][1] for i in idsq if i in d and d[i][1] is not None]; log(f"august, strat and 106 {m}: {sum(r)}/{len(r)}={sum(r)/len(r):.3f}")

# B3. Variance arm without GPT, logic of 04_self_agreement.py
log("\n== B3. Variance arm without GPT: 8 models, 2 calls each, t=0,7, 100 questions ==")
SUB = json.load(open(os.path.join(META, "variance_subsample_100.json")))["orig_idx"]; SUBS = set(SUB)
Dv = {}
for p in sorted(glob.glob(os.path.join(RES, "variance_arm_*_2026-08-06.jsonl"))):
    m = os.path.basename(p)[len("variance_arm_"):-len("_2026-08-06.jsonl")]
    if m == "gpt-5.6-sol": continue
    rec = {}
    for r in jl(p):
        if r.get("answer") and r["orig_idx"] in SUBS and r.get("conf") is not None:
            a = r["answer"]; ref = cf.is_refusal(a); rec[(r["orig_idx"], r["sample_idx"])] = (a, False if ref else grade_cached(a, r["gold"])[0], ref, r["conf"])
    Dv[m] = rec
Q = {i: k for k, i in enumerate(SUB)}; nq = len(SUB); S3 = (0, 1, 2); ML = sorted(Dv); assert len(ML) == 8
def row_counts(M, N=None, keep=None):
    a = np.zeros((6, nq)); dm = Dv[M]; dn = Dv[N] if N else None
    for i in SUB:
        for s in S3:
            if (i, s) not in dm: continue
            x, kx, rx, fx = dm[(i, s)]
            others = [(t, dm.get((i, t))) for t in S3 if t != s] if N is None else [(s, dn.get((i, s)))]
            for t, y in others:
                if y is None: continue
                a[0, Q[i]] += 1; op = open_gate(x, rx, y[0], y[2]) and (keep is None or (i, s, t) in keep)
                if op:
                    a[1, Q[i]] += 1
                    if kx is not None: a[2, Q[i]] += 1; a[3, Q[i]] += kx
                if kx is False:
                    a[4, Q[i]] += 1; a[5, Q[i]] += (not op)
    return a
def rts(a, w=None):
    w = np.ones(nq) if w is None else w; n, o, r, k, e, c = (a * w).sum(axis=1)
    return dict(cov=o / n, ppv=k / r if r else np.nan, caught=c / e if e else np.nan, k=k, r=r, c=c, e=e)
def thinned(M, cov):
    dm = Dv[M]; it = []; tot = 0
    for i in SUB:
        for s in S3:
            if (i, s) not in dm: continue
            x, kx, rx, fx = dm[(i, s)]
            for t in S3:
                if t == s or (i, t) not in dm: continue
                tot += 1; y = dm[(i, t)]
                if open_gate(x, rx, y[0], y[2]): it.append((min(fx, y[3]), i, s, t))
    r = np.random.default_rng(SEED + 122); it.sort(key=lambda z: (-z[0], r.random()))
    return {(i, s, t) for _, i, s, t in it[:int(round(cov * tot))]}
SELF = {m: row_counts(m) for m in ML}; CROSS = {(m, n): row_counts(m, n) for m in ML for n in ML if m != n}; TH = {}
for (m, n), a in CROSS.items():
    c = rts(a)["cov"]; TH[(m, n)] = row_counts(m, None, thinned(m, c)) if rts(SELF[m])["cov"] >= c else SELF[m]
def pool(wq, wm):
    sa = sum(SELF[m] * wm[m] * sum(wm[n] for n in ML if n != m) for m in ML)
    ca = sum(CROSS[(m, n)] * wm[m] * wm[n] for m in ML for n in ML if m != n)
    ta = sum(TH[(m, n)] * wm[m] * wm[n] for m in ML for n in ML if m != n)
    return rts(sa, wq), rts(ca, wq), rts(ta, wq)
one = {m: 1.0 for m in ML}; ps, pc, pt_ = pool(np.ones(nq), one); rg = np.random.default_rng(SEED + 123); RS = defaultdict(list)
for b in range(B):
    wq = rg.multinomial(nq, np.ones(nq) / nq).astype(float); cnt = rg.multinomial(8, np.ones(8) / 8); wm = {m: float(v) for m, v in zip(ML, cnt)}
    s_, c_, t_ = pool(wq, wm)
    for k, v in (("dp", c_["ppv"] - s_["ppv"]), ("dpt", c_["ppv"] - t_["ppv"]), ("dc", c_["caught"] - s_["caught"]), ("dct", c_["caught"] - t_["caught"]), ("sp", s_["ppv"]), ("cp", c_["ppv"]), ("sc", s_["cov"]), ("cc", c_["cov"])): RS[k].append(v)
ci = {k: pct(v) for k, v in RS.items()}
log(f"self-agreement: coverage {ps['cov']:.3f} [{ci['sc'][0]:.3f};{ci['sc'][1]:.3f}], PPV {ps['ppv']:.3f} [{ci['sp'][0]:.3f};{ci['sp'][1]:.3f}], caught {ps['caught']:.3f}")
log(f"two labs: coverage {pc['cov']:.3f} [{ci['cc'][0]:.3f};{ci['cc'][1]:.3f}], PPV {pc['ppv']:.3f} [{ci['cp'][0]:.3f};{ci['cp'][1]:.3f}], caught {pc['caught']:.3f}")
log(f"difference PPV cross minus self (as is): {pc['ppv']-ps['ppv']:+.3f} [{ci['dp'][0]:+.3f};{ci['dp'][1]:+.3f}]")
log(f"difference PPV at equal coverage: {pc['ppv']-pt_['ppv']:+.3f} [{ci['dpt'][0]:+.3f};{ci['dpt'][1]:+.3f}]; self-agreement thinned PPV {pt_['ppv']:.3f}")
log(f"caught difference (as is): {pc['caught']-ps['caught']:+.3f} [{ci['dc'][0]:+.3f};{ci['dc'][1]:+.3f}]")
log(f"caught difference at equal coverage: {pc['caught']-pt_['caught']:+.3f} [{ci['dct'][0]:+.3f};{ci['dct'][1]:+.3f}]; self-agreement thinned caught {pt_['caught']:.3f}")
rw = []
for m in ML:
    cr = rts(np.sum([CROSS[(m, n)] for n in ML if n != m], axis=0)); th = rts(np.sum([TH[(m, n)] for n in ML if n != m], axis=0)); se = rts(SELF[m])
    log(f"{m}: self PPV {se['ppv']:.3f} coverage {se['cov']:.3f}; cross PPV {cr['ppv']:.3f} coverage {cr['cov']:.3f}; equal coverage: cross minus self PPV {cr['ppv']-th['ppv']:+.3f}, caught {cr['caught']-th['caught']:+.3f}")
    rw.append(dict(model=m, self_ppv=se["ppv"], self_cov=se["cov"], cross_ppv=cr["ppv"], cross_cov=cr["cov"], eq_d_ppv=cr["ppv"] - th["ppv"], eq_d_caught=cr["caught"] - th["caught"]))
write_csv("12_self_agreement_without_gpt.csv", rw)

# tail api-fallback in the 100 comparison questions
log("\n== tail api-fallback gpt-5.6-sol and 100 comparison questions ==")
raw = {}
for r in jl(os.path.join(RES, "august_arm_gpt-5.6-sol_2026-08-03.jsonl")): raw[r["orig_idx"]] = r
fb = sorted(i for i, r in raw.items() if r.get("channel") == "api-fallback")
ins = sorted(set(fb) & SUBS); d = T["aug-flag11"]["gpt-5.6-sol"][1]
log(f"records api-fallback (last record per question): {len(fb)}: {fb}")
log(f"of them in the 100 comparison questions: {len(ins)}: {[(i, d[i][1] if i in d else None, raw[i].get('conf')) for i in ins]}")
ids = [i for i in SUB if i in d]; okall = sum(1 for i in ids if d[i][1] is True)
cl = [i for i in ids if i not in fb]; okcl = sum(1 for i in cl if d[i][1] is True)
log(f"wave on 100: {okall}/{len(ids)}={okall/len(ids):.3f}; client records only: {okcl}/{len(cl)}={okcl/len(cl):.3f}")
chs = defaultdict(int)
for i in ids: chs[raw[i].get("channel")] += 1
log("record channels in the 100 questions:", dict(chs))
vs = [r for r in jl(os.path.join(RES, "variance_arm_gpt-5.6-sol_2026-08-06.jsonl")) if r.get("answer")]
vs99 = [r for r in vs if r["orig_idx"] in set(cl)]; okv = sum(1 for r in vs99 if grade_cached(r["answer"], r["gold"])[0] is True)
log(f"API on the same {len(cl)} questions: {okv}/{len(vs99)}={okv/len(vs99):.3f}; gap client minus API {okcl/len(cl)-okv/len(vs99):+.3f}")
log("\nDone.")
