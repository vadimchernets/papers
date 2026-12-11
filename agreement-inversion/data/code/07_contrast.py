#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task 7. Contrast: july mid-tier models (0/342) versus flagships on the same 106.
Part A: reproduction of 0/342 with the logic of the earlier week-1 analysis, panels and leave-panel-out.
Part B: one engine (cf) on the same 106: panels and pairs, july/august/october, with the arm GPT and without it.
Part C: symmetric difficulty: hardest quintile by its own tier excluding the pair itself, so the 106 are not selected by failure of only one tier."""
import sys, os, unicodedata, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

B = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
log = Log("07_contrast.txt"); T = load_all()
# ---------- A. Logic of the earlier analysis, verbatim
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode(); s = s.lower().strip()
    s = re.sub(r"\b(the|a|an)\b", " ", s); s = re.sub(r"[^\w\s.]", " ", s); return re.sub(r"\s+", " ", s).strip()
def string_match(answer, gold):
    na, ng = norm(answer), norm(gold)
    if not na or not ng: return None
    if na == ng: return True
    if len(ng) >= 4 and (ng in na or na in ng): return True
    if re.fullmatch(r"[\d.,\s-]+", ng):
        return set(re.findall(r"\d+(?:\.\d+)?", ng)) == set(re.findall(r"\d+(?:\.\d+)?", na)) or None
    return None
_STOP = {"the", "a", "an", "of", "in", "on", "at", "de", "la", "le", "dr", "mr", "ms"}
def _toks(s): return {t for t in re.findall(r"[a-z0-9]+", (s or "").lower()) if t not in _STOP}
def definitely_different(a, b):
    ta, tb = _toks(a), _toks(b)
    if not ta or not tb: return False
    return len(ta) <= 8 and len(tb) <= 8 and not (ta & tb)
def agree(v, p):
    vc, pc = v["correct"], p["correct"]
    if vc and pc: return True
    if vc != pc: return False
    if v.get("method") == "refusal": return False
    eq = string_match(v["answer"], p["answer"])
    if eq is not None: return eq
    if definitely_different(v["answer"], p["answer"]): return False
    return None
fr = loadj("frontier_graded.jsonl"); lo = loadj("local_simpleqa_graded.jsonl")
PANELS = {"US-frontier": ["anthropic", "openai", "google"], "CN-frontier": ["deepseek", "alibaba", "moonshot"], "cross-bloc": ["anthropic", "deepseek", "mistral"]}
def panel_cells(quint_by_panel):
    res = defaultdict(lambda: [0, 0, 0, 0])
    for name, panel in PANELS.items():
        Q = quint_by_panel[name]
        for i in sorted({i for (i, p) in fr if p == panel[0]}):
            gs = {p: fr.get((i, p)) for p in panel}
            if any(g is None for g in gs.values()) or i not in Q: continue
            for p in panel:
                g = gs[p]; rep = any(agree(gs[o], g) is True for o in panel if o != p); t = res[(name, Q[i])]
                if rep: t[0] += 1 if g["correct"] else 0; t[1] += 1
                else: t[2] += 1 if g["correct"] else 0; t[3] += 1
    return res
Q0 = {n: QUINT for n in PANELS}
c0 = panel_cells(Q0)
s = [sum(c0[(n, 0)][k] for n in PANELS) for k in range(4)]
log(f"A1. July Q1, logic of the earlier analysis: {s[0]}/{s[1]} agreeing are correct; {s[2]}/{s[3]} disagreeing are correct", {n: tuple(c0[(n, 0)]) for n in PANELS})
assert s[0] == 0 and s[1] == 342
def quint_lpo(panel):
    qn, qd = defaultdict(int), defaultdict(int)
    # the panel is excluded only from the 9 API-models: the local model is also called "mistral" and stays (13 models, as in leave_panel_out.py)
    for (i, p), g in [x for x in fr.items() if x[0][1] not in panel] + list(lo.items()):
        qn[i] += 1 if g["correct"] else 0; qd[i] += 1
    qs = sorted(qd, key=lambda i: (qn[i] / qd[i], i))
    return {i: min(4, r * 5 // len(qs)) for r, i in enumerate(qs)}
QL = {n: quint_lpo(p) for n, p in PANELS.items()}; cl = panel_cells(QL)
s = [sum(cl[(n, 0)][k] for n in PANELS) for k in range(4)]
log(f"A2. Leave-panel-out Q1: {s[0]}/{s[1]} ; by panel", {n: tuple(cl[(n, 0)]) for n in PANELS})

# ---------- B. One engine on 106
PAN_AUG = {"US (Claude, GPT, Gemini)": ["claude-fable-5", "gpt-5.6-sol", "gemini-3.1-pro"], "CN (DeepSeek, Qwen, Kimi)": ["deepseek-v4-pro", "qwen-max", "kimi-k3"], "cross-bloc (Claude, DeepSeek, Mistral)": ["claude-fable-5", "deepseek-v4-pro", "mistral-medium-3.5"]}
PAN_JUL = {"US (Claude, GPT, Gemini)": ["claude-haiku-4-5", "gpt-5-mini", "gemini-3.6-flash"], "CN (DeepSeek, Qwen, Kimi)": ["deepseek-chat", "qwen-plus", "kimi-k3"], "cross-bloc (Claude, DeepSeek, Mistral)": ["claude-haiku-4-5", "deepseek-chat", "mistral-small"]}
def panel_table(M, pans, ids):
    """Question-panel-member rows: repeated? correct?"""
    out = []
    for name, panel in pans.items():
        for i in ids:
            ds = [M[p][1].get(i) for p in panel]
            if any(x is None for x in ds): continue
            for k, x in enumerate(ds):
                rep = any(open_gate(x[0], x[2], ds[o][0], ds[o][2]) for o in range(3) if o != k)
                if rep and x[1] is not None: out.append((name, i, bool(x[1])))
    return out
def boot_panel(tab, name=None):
    tt = [t for t in tab if name is None or t[0] == name]
    k = sum(t[2] for t in tt); n = len(tt)
    qs = sorted({t[1] for t in tt})
    if not qs: return k, n, (float("nan"), float("nan"))
    ix = {q: j for j, q in enumerate(qs)}; a = np.zeros(len(qs)); c = np.zeros(len(qs))
    for t in tt: a[ix[t[1]]] += t[2]; c[ix[t[1]]] += 1
    rng = np.random.default_rng(SEED + 70); v = []
    for _ in range(B):
        w = rng.multinomial(len(qs), np.ones(len(qs)) / len(qs)); v.append((w * a).sum() / max((w * c).sum(), 1))
    return k, n, pct(v)
ids106 = sorted(HARD); rows = []
log("\nB1. Panels on 106, one engine cf (grader and equivalence as for flagships); correct among repeated; interval: bootstrap by question")
for tier, M, pans in (("july mid-tier", T["july-mid"], PAN_JUL), ("august flagships", T["aug-flag11"], PAN_AUG)):
    tab = panel_table(M, pans, ids106)
    for nm in list(pans) + [None]:
        k, n, ci = boot_panel(tab, nm); lab = nm or "all 3 panels"
        log(f"{tier} | {lab} | {k}/{n} = {100*k/max(n,1):.1f}% [{100*ci[0]:.1f};{100*ci[1]:.1f}]")
        rows.append(dict(part="panel", tier=tier, members=lab, K=k, N=n, share=k / max(n, 1), lo=ci[0], hi=ci[1]))

eng = Engine(); groups = {}
def add_group(name, wave, cond, f=lambda i: True):
    M = T[wave]; ids = [i for i in sorted(set().union(*[set(d) for _, (l, d) in M.items()])) if f(i)]
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 != l2 and cond(m1, m2):
            r = eng.add(wave, name, m1, l1, d1, m2, l2, d2, ids, min_n=5)
            if r is not None: groups.setdefault(name, []).append(r)
h = lambda i: i in HARD; gpt = lambda m: m.startswith("gpt-")
all_ = lambda a, b_: True
add_group("july, all pairs", "july-mid", all_, h)
add_group("july, without gpt-5-mini", "july-mid", lambda a, b_: not (gpt(a) or gpt(b_)), h)
add_group("july, gpt-5-mini+haiku", "july-mid", lambda a, b_: {a, b_} == {"gpt-5-mini", "claude-haiku-4-5"}, h)
add_group("august, all pairs", "aug-flag11", all_, h)
add_group("august, only pairs with GPT", "aug-flag11", lambda a, b_: gpt(a) or gpt(b_), h)
add_group("august, without GPT", "aug-flag11", lambda a, b_: not (gpt(a) or gpt(b_)), h)
add_group("august, gpt-5.6-sol+fable-5", "aug-flag11", lambda a, b_: {a, b_} == {"gpt-5.6-sol", "claude-fable-5"}, h)
add_group("august, Claude+Gemini", "aug-flag11", lambda a, b_: {a, b_} == {"gemini-3.1-pro", "claude-fable-5"}, h)
add_group("october, all pairs GPT+Claude", "oct-hard106", all_)
add_group("october, 6.1-sol+Opus", "oct-hard106", lambda a, b_: {a, b_} == {"gpt-6.1-sol", "claude-opus-5-5"})
add_group("october, 6.1-sol+Fable", "oct-hard106", lambda a, b_: {a, b_} == {"gpt-6.1-sol", "claude-fable-5-1"})
# C. Symmetric difficulty: hardest quintile by its own tier excluding the pair itself
def add_lpo(name, wave, cond, exclude=()):
    M = {m: v for m, v in T[wave].items() if m not in exclude}
    for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
        if l1 == l2 or not cond(m1, m2): continue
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
add_lpo("own tier: july", "july-mid", all_)
add_lpo("own tier: august", "aug-flag11", all_, exclude=("muse-spark-1.1",))
add_lpo("own tier: august without GPT", "aug-flag11", all_, exclude=("muse-spark-1.1", "gpt-5.6-sol"))
eng.freeze(); C0 = eng.counts()
cm1 = [c["m1"] for c in eng.cells]; cm2 = [c["m2"] for c in eng.cells]
def stat(C, r, cw):
    w = cw[r]; k = (C["rok_o"][r] * w).sum(); o = (C["rres_o"][r] * w).sum(); ok = (C["rok"][r] * w).sum(); rr = (C["rres"][r] * w).sum(); op = (C["open"][r] * w).sum(); nn = (C["nall"][r] * w).sum()
    # accuracy of agreeing, both orientations coincide except mixed; the more accurate member is released
    return k / o if o else np.nan, k, o, ok / rr if rr else np.nan, op / nn if nn else np.nan
one = np.ones(len(eng.cells)); rng = np.random.default_rng(SEED + 71); RR = {g_: [] for g_ in groups}; DF = defaultdict(list)
ctr = [("august, all pairs", "july, all pairs"), ("august, without GPT", "july, without gpt-5-mini"), ("august, gpt-5.6-sol+fable-5", "july, gpt-5-mini+haiku"),
       ("own tier: august Q1", "own tier: july Q1"), ("own tier: august without GPT Q1", "own tier: july Q1")]
for b in range(B):
    wq = boot_q(eng, rng); wm = boot_m(rng); cw = np.array([wm[a] * wm[c] for a, c in zip(cm1, cm2)]); C = eng.counts(wq)
    vals = {}
    for g_, r in groups.items():
        r = np.array(r)
        if cw[r].sum() == 0: continue
        vals[g_] = stat(C, r, cw); RR[g_].append(vals[g_][0])
    for x, y in ctr:
        if x in vals and y in vals: DF[(x, y)].append(vals[x][0] - vals[y][0])
log("\nB2 and C. Pairs of different labs; K/O: correct among agreeing resolved; interval: question x model")
for g_, r in groups.items():
    p = stat(C0, np.array(r), one); ci = pct(RR[g_]); w_ = wilson(p[1], p[2])
    log(f"{g_} | pairs {len(r)} | coverage {p[4]:.3f} | {int(p[1])}/{int(p[2])} = {100*p[0]:.1f}% resampling [{100*ci[0]:.1f};{100*ci[1]:.1f}] Wilson [{100*w_[1]:.1f};{100*w_[2]:.1f}] | released accuracy. {p[3]:.3f} | mode {'I' if p[0]<.5 else '>=II'}")
    rows.append(dict(part="pairs", tier="", members=g_, K=int(p[1]), N=int(p[2]), share=p[0], lo=ci[0], hi=ci[1], coverage=p[4], accuracy=p[3]))
log("\nContrasts, difference PPV, question x model")
for (x, y), v in DF.items():
    a, b_ = stat(C0, np.array(groups[x]), one)[0], stat(C0, np.array(groups[y]), one)[0]; ci = pct(v)
    log(f"{x} minus {y}: {100*(a-b_):+.1f} pp. [{100*ci[0]:+.1f};{100*ci[1]:+.1f}]")
    rows.append(dict(part="contrast", members=f"{x} minus {y}", share=a - b_, lo=ci[0], hi=ci[1]))
write_csv("07_contrast.csv", rows, ["part", "tier", "members", "K", "N", "share", "lo", "hi", "coverage", "accuracy"])

# Separate disputable references from the analysis of 106 (adjudication of the 106): sensitivity is given in 11_channel_grader.py
log("\nDone.")
