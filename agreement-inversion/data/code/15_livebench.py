#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""External check: LiveBench (model_answer + model_judgment; data/external/livebench/). No model calls, constants are frozen.
Tasks with a short final answer are used: math_comp (five-fold letter), zebra_puzzle, spatial, web_of_lies_v2. Correctness: the final answer equals ground_truth from the sets livebench/math and livebench/reasoning (no extracted final answer = wrong). Agreement: equality of the normalized final answer.
This is not an open factual answer: for math_comp five options, for web_of_lies a short yes/no set, so error agreement is mechanically higher here."""
import sys, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
B = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
log = Log("15_livebench.txt"); DD = os.path.join(EXT, "livebench")
A = pd.read_parquet(DD + "/model_answer.parquet"); GQ = pd.concat([pd.read_parquet(DD + "/q_math.parquet")[["question_id", "task", "ground_truth"]], pd.read_parquet(DD + "/q_reasoning.parquet")[["question_id", "task", "ground_truth"]]])
TASKS = ["math_comp", "zebra_puzzle", "spatial", "web_of_lies_v2"]
A = A[A.task.isin(TASKS)]; GQ = GQ[GQ.task.isin(TASKS)]
def lab(m):
    x = m.lower()
    if x.startswith("/") or "merged" in x or "acm_rewrite" in x or "reflection" in x or "smaug" in x or "hermes" in x or "starling" in x: return None
    for k, v in (("claude", "anthropic"), ("gpt", "openai"), ("chatgpt", "openai"), ("o1", "openai"), ("gemini", "google"), ("gemma", "google"), ("llama", "meta"), ("mistral", "mistral"), ("mixtral", "mistral"), ("open-mistral", "mistral"), ("command", "cohere"), ("qwen", "alibaba"), ("deepseek", "deepseek"), ("phi-", "microsoft"), ("yi-", "01ai"), ("grok", "xai"), ("nova", "amazon"), ("jamba", "ai21")):
        if x.startswith(k) or (k in ("llama", "qwen") and k in x): return v
    return None
def extract(t, task):
    if task == "math_comp":
        m = re.findall(r"([A-Ea-e])\1{4}", t)
        if m: return m[-1].upper()
        m = re.findall(r"\b(\d{3})\b", t[-300:]); return m[-1] if m else None
    so = re.findall(r"<solution>\s*(.*?)\s*</solution>", t, flags=re.S)
    if so:
        s = re.sub(r"[^a-z0-9, ]", "", so[-1].lower()); s = re.sub(r"\s*,\s*", ",", s); return s or None
    m = re.findall(r"\*{2,3}\s*([^*\n]{1,60}?)\s*\*{2,3}", t)
    if not m: return None
    s = m[-1].strip().lower(); s = re.sub(r"[^a-z0-9, ]", "", s); s = re.sub(r"\s*,\s*", ",", s)
    return s or None
ANS = defaultdict(dict); LABS = {}
for r in A.itertuples():
    l = lab(r.model_id)
    if l is None: continue
    LABS[r.model_id.lower()] = l
    tt = r.choices[0]["turns"][-1] if len(r.choices) else ""
    x = extract(tt or "", r.task)
    if x: ANS[r.model_id.lower()][r.question_id] = x
GOLD = {}; TQ = {}
for r in GQ.itertuples():
    g_ = str(r.ground_truth).strip(); GOLD[r.question_id] = g_.upper() if r.task == "math_comp" else re.sub(r"\s*,\s*", ",", re.sub(r"[^a-z0-9, ]", "", g_.lower())); TQ[r.question_id] = r.task
SC = defaultdict(dict)
for r in A.itertuples():
    if LABS.get(r.model_id.lower()) is None or r.question_id not in GOLD: continue
    SC[r.model_id.lower()][r.question_id] = 1.0 if ANS[r.model_id.lower()].get(r.question_id) == GOLD[r.question_id] else 0.0
ML = sorted(m for m in ANS if m in SC and len(SC[m]) >= 200); Q = sorted(TQ); qx = {q: k for k, q in enumerate(Q)}; nm, nq = len(ML), len(Q)
log(f"models {nm}, labs {len({LABS[m] for m in ML})}, questions {nq}, by task", {t: sum(1 for q in Q if TQ[q] == t) for t in TASKS})
res = np.zeros((nm, nq), bool); ok = np.zeros((nm, nq), bool); key = np.full((nm, nq), None, object)
for j, m in enumerate(ML):
    for q, s in SC[m].items():
        if q in qx: res[j, qx[q]] = True; ok[j, qx[q]] = s >= 1.0
    for q, x in ANS[m].items():
        if q in qx: key[j, qx[q]] = x
log("share of solved answers with an extracted final answer: %.3f" % (np.mean([key[j, q] is not None for j in range(nm) for q in range(nq) if res[j, q]])))
PA = [(a, b_) for a in range(nm) for b_ in range(a + 1, nm) if LABS[ML[a]] != LABS[ML[b_]]]; ia = np.array([a for a, _ in PA]); ib = np.array([b_ for _, b_ in PA])
op = np.zeros((len(PA), nq), bool)
for r, (a, b_) in enumerate(PA):
    for q in range(nq):
        if key[a, q] is not None and key[a, q] == key[b_, q]: op[r, q] = True
masks = {t: np.array([TQ[q] == t for q in Q]) for t in TASKS}; both_t = (res[ia] & res[ib])
def S(t, w):
    m = masks[t] * w; n = both_t.dot(m); bc = ok[ia] & ok[ib]; bw = both_t & ~ok[ia] & ~ok[ib]
    return dict(n=n, a1=(both_t & ok[ia]).dot(m) / np.maximum(n, 1e-9), a2=(both_t & ok[ib]).dot(m) / np.maximum(n, 1e-9), obc=(bc & op).dot(m), obw=(bw & op).dot(m), bw=bw.dot(m))
S0 = {t: S(t, np.ones(nq)) for t in TASKS}; US = {t: (S0[t]["obc"] + S0[t]["obw"]) >= 20 for t in TASKS}
def ma(SS, u, cw):
    u = u & ((SS["obc"] + SS["obw"]) > 0)
    if u.sum() == 0: return None
    obs = SS["obc"][u] / (SS["obc"][u] + SS["obw"][u]); a1, a2 = SS["a1"][u], SS["a2"][u]; f = np.zeros(u.sum(), bool); w = cw[u]
    pf = predict(FROZEN, a1, a2, f)["ppv"]; pi = predict(FROZEN, a1, a2, f, mode="indep")["ppv"]; pb = np.maximum(a1, a2)
    return (np.nan_to_num(np.abs(pf - obs)) * w).sum(), (np.nan_to_num(np.abs(pi - obs)) * w).sum(), (np.abs(pb - obs) * w).sum(), (np.nan_to_num(pf - obs) * w).sum(), w.sum()
rows = []
one = np.ones(len(PA)); log("\ntask | cells | formula | independent | best | formula shift | F/W | PPV pool")
tot = np.zeros(5)
for t in TASKS:
    x = ma(S0[t], US[t], one)
    if x is None: log(t, "no cells with >= 20 open"); continue
    tot += np.array(x); s = S0[t]
    log(f"{t} | {int(x[4])} | {x[0]/x[4]:.3f} | {x[1]/x[4]:.3f} | {x[2]/x[4]:.3f} | {x[3]/x[4]:+.3f} | {s['obw'].sum()/s['bw'].sum():.3f} | {s['obc'].sum()/(s['obc'].sum()+s['obw'].sum()):.3f}")
    rows.append(dict(task=t, cells=int(x[4]), formula=x[0] / x[4], independent=x[1] / x[4], best=x[2] / x[4], shift=x[3] / x[4], fw=s["obw"].sum() / s["bw"].sum()))
rng = np.random.default_rng(SEED + 150); R_ = []
for b in range(B):
    wq = rng.multinomial(nq, np.ones(nq) / nq).astype(float); wm = rng.multinomial(nm, np.ones(nm) / nm).astype(float); cw = wm[ia] * wm[ib]; t_ = np.zeros(5)
    for t in TASKS:
        x = ma(S(t, wq), US[t], cw)
        if x is not None: t_ += np.array(x)
    if t_[4] > 0: R_.append((t_[0] / t_[4], (t_[0] - t_[1]) / t_[4], (t_[0] - t_[2]) / t_[4]))
    if b % 100 == 0: print(b, flush=True)
R_ = np.array(R_); c = [pct(R_[:, k]) for k in range(3)]
log(f"\nall cells: {int(tot[4])} | formula {tot[0]/tot[4]:.3f} [{c[0][0]:.3f};{c[0][1]:.3f}] | independent {tot[1]/tot[4]:.3f} | best {tot[2]/tot[4]:.3f} | vs indep. {(tot[0]-tot[1])/tot[4]:+.3f} [{c[1][0]:+.3f};{c[1][1]:+.3f}] | vs best {(tot[0]-tot[2])/tot[4]:+.3f} [{c[2][0]:+.3f};{c[2][1]:+.3f}] | shift {tot[3]/tot[4]:+.3f}")
write_csv("15_livebench.csv", rows); log("\nDone.")
