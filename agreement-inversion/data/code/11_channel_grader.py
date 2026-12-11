#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Channel audit and grader sensitivity.
Part A: channel audit: what the files say about possible search in the arms Codex CLI.
Part B: grader sensitivity: the engine grades the whole answer; long answers with a parenthetical explanation give a false "wrong". Sensitivity only, the main score does not change."""
import sys, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

log = Log("11_channel_grader.txt"); T = load_all()
URL = re.compile(r"https?://|\]\(|utm_source|turn\d+search")
log("A1. Links in the answer text (by wave files). The prompt does not ask for links; a link with a real identifier does not occur without a source or is hallucinated.")
rows = []
for w in ("aug-flag11", "aug-fresh", "oct-fresh", "oct-hard106", "oct-strat"):
    for m, (l, d) in sorted(T[w].items()):
        u = [i for i, v in d.items() if URL.search(v[0])]; ln = np.median([len(v[0]) for v in d.values()])
        rows.append(dict(wave=w, model=m, answers=len(d), with_link=len(u), median_length=float(ln), search_possible=suspect(w, m)))
        if u or m.startswith(("gpt", "claude")): log(f"  {w} {m}: links {len(u)}/{len(d)}; median answer length {ln:.0f}")
write_csv("11_links_and_length.csv", rows)

log("\nA2. The same gpt-5.6-sol on the same 100 questions: Codex CLI (wave, effort medium) versus API (t=0,7, effort none); for comparison, other models of the same arm")
SUB = json.load(open(os.path.join(META, "variance_subsample_100.json")))["orig_idx"]
import glob
V2W = {"deepseek-v4-pro": "deepseek-v4-pro", "kimi-k3": "kimi-k3", "grok-4.5": "grok-4.5", "gemini-3.1-pro-preview": "gemini-3.1-pro", "gpt-5.6-sol": "gpt-5.6-sol", "ernie-4.5-vl-424b-a47b": "ernie-4.5-vl-424b", "qwen-max": "qwen-max", "glm-5.2": "glm-5.2", "mistral-medium-3.5": "mistral-medium-3.5"}
rv = []
for p in sorted(glob.glob(os.path.join(RES, "variance_arm_*_2026-08-06.jsonl"))):
    vm = os.path.basename(p)[len("variance_arm_"):-len("_2026-08-06.jsonl")]; wm = V2W[vm]
    samples = [r for r in jl(p) if r.get("answer")]
    x = [grade_cached(r["answer"], r["gold"])[0] for r in samples]; okv = sum(1 for v in x if v is True); ev = sum(cf.norm(r["answer"]) == cf.norm(r["gold"]) for r in samples)
    gold = {r["orig_idx"]: r["gold"] for r in samples}
    d = T["aug-flag11"][wm][1]; ids = [i for i in SUB if i in d and i in gold]
    okw = sum(1 for i in ids if d[i][1] is True); ew = sum(cf.norm(d[i][0]) == cf.norm(gold[i]) for i in ids)
    log(f"  {wm:22s} wave {okw}/{len(ids)}={okw/len(ids):.3f}, echo {ew/len(ids):.3f} | arm t=0,7 {okv}/{len(samples)}={okv/len(samples):.3f}, echo {ev/len(samples):.3f} | difference {okw/len(ids)-okv/len(samples):+.3f}")
    rv.append(dict(model=wm, wave_accuracy=okw / len(ids), arm_accuracy=okv / len(samples), wave_echo=ew / len(ids), arm_echo=ev / len(samples), difference=okw / len(ids) - okv / len(samples)))
write_csv("11_cli_api_100.csv", rv)
d = T["aug-flag11"]["gpt-5.6-sol"][1]; raw = {}
for r in jl(os.path.join(RES, "august_arm_gpt-5.6-sol_2026-08-03.jsonl")): raw[r["orig_idx"]] = r
fb = [i for i, r in raw.items() if r.get("channel") == "api-fallback" and i in d]
cl = [i for i, r in raw.items() if str(r.get("channel", "")).startswith("codex") and i in d]
okf = sum(1 for i in fb if d[i][1] is True); okc = sum(1 for i in cl if d[i][1] is True)
rf = sum(1 for i in fb if d[i][1] is not None); rc = sum(1 for i in cl if d[i][1] is not None)
log(f"\nA3. Within the wave gpt-5.6-sol: Codex CLI {okc}/{rc}={okc/rc:.3f}; api-fallback {okf}/{rf}={okf/max(rf,1):.3f} (entry total; questions selected by the failure CLI, not at random)")
tk = [r["total_tokens"] for r in raw.values() if r.get("total_tokens")]
log(f"A4. Call tokens Codex CLI in august: median {np.median(tk):.0f}, share > 6000: {np.mean(np.array(tk)>6000):.3f}, > 9000: {np.mean(np.array(tk)>9000):.3f}, > 15000: {np.mean(np.array(tk)>15000):.3f}. Extra tokens may be reasoning or search; the event file was not saved, so they cannot be told apart.")
log("A5. Wave manifest: for Claude recorded web_search_requests=0, for Mistral tools_available=[]. Is there a record of search being disabled for Codex?")
log("   (the wave manifest is not part of this package; the original run found no manifest line stating that search was disabled for the Codex arm)")

# ---------- B. Grader sensitivity
def strip_answer(a):
    """First part of the answer: removes parentheses and the tail after a semicolon, links in markdown, «About»."""
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", a)
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.split(r";|\s[-–—]\s", s)[0]
    s = re.sub(r"^\s*(about|approximately|around)\s+", "", s, flags=re.I)
    s = s.strip(" .,")
    return s or a
def regrade(a, gold):
    return grade_cached(strip_answer(a), gold)[0]
def eval_set(Tx, w, a, b_, ids=None):
    da, db = Tx[w][a][1], Tx[w][b_][1]; I = [i for i in (ids or sorted(set(da) & set(db))) if i in da and i in db]
    o = [i for i in I if open_gate(strip_answer(da[i][0]), da[i][2], strip_answer(db[i][0]), db[i][2])]
    k = sum(1 for i in o if da[i][1] is True); n = sum(1 for i in o if da[i][1] is not None)
    sk = sum(1 for i in I if da[i][1] is True); sn = sum(1 for i in I if da[i][1] is not None)
    return len(o), k, n, sk, sn, len(I)
def eval_base(Tx, w, a, b_):
    da, db = Tx[w][a][1], Tx[w][b_][1]; I = sorted(set(da) & set(db))
    o = [i for i in I if open_gate(da[i][0], da[i][2], db[i][0], db[i][2])]
    k = sum(1 for i in o if da[i][1] is True); n = sum(1 for i in o if da[i][1] is not None)
    sk = sum(1 for i in I if da[i][1] is True); sn = sum(1 for i in I if da[i][1] is not None)
    return len(o), k, n, sk, sn, len(I)
Ts = load_all(grader=regrade)
log("\nB1. Sensitivity: grading the first part of the answer (without parentheses and tail) versus the full answer. The first model is the release.")
P = [("aug-flag", "gpt-5.6-sol", "claude-fable-5"), ("oct-fresh", "gpt-6.1-sol", "claude-opus-5-5"), ("oct-fresh", "gpt-6.1-sol", "claude-fable-5-1"), ("oct-hard106", "gpt-6.1-sol", "claude-opus-5-5"), ("oct-hard106", "gpt-6.1-sol", "claude-fable-5-1"), ("oct-hard106", "gpt-6-astra", "claude-opus-5-5"), ("oct-hard106", "gpt-6-sol", "claude-opus-5-5"),
     ("oct-strat", "gpt-6.1-sol", "claude-opus-5-5"), ("oct-strat", "gpt-6.1-sol", "claude-fable-5-1"), ("oct-strat", "gpt-6-astra", "claude-opus-5-5")]
rg = []
for w, a, b_ in P:
    x = eval_base(T, w, a, b_); y = eval_set(Ts, w, a, b_)
    log(f"{w} {a}+{b_}: main open {x[0]}/{x[5]}, {x[1]}/{x[2]}={x[1]/max(x[2],1):.3f}, solo {x[3]}/{x[4]}={x[3]/max(x[4],1):.3f} | sensitivity open {y[0]}/{y[5]}, {y[1]}/{y[2]}={y[1]/max(y[2],1):.3f}, solo {y[3]}/{y[4]}={y[3]/max(y[4],1):.3f}")
    rg.append(dict(wave=w, first=a, second=b_, open_n=x[0], K=x[1], O=x[2], solo_K=x[3], solo_N=x[4], open_n_s=y[0], K_s=y[1], O_s=y[2], solo_K_s=y[3], solo_N_s=y[4]))
write_csv("11_grader_sensitivity.csv", rg)
log("\nB2. How many grades changed: wrong -> correct, by model")
for w in ("aug-flag", "oct-fresh", "oct-hard106", "oct-strat", "july-mid"):
    for m, (l, d) in sorted(T[w].items()):
        d2 = Ts[w][m][1]
        ch = sum(1 for i in d if d[i][1] is False and d2[i][1] is True); rv_ = sum(1 for i in d if d[i][1] is True and d2[i][1] is False); un = sum(1 for i in d if d[i][1] is None and d2[i][1] is True)
        if w != "july-mid" or m in ("gpt-5-mini", "claude-haiku-4-5"): log(f"  {w} {m}: wrong->correct {ch}, unresolved->correct {un}, correct->wrong {rv_}; of {len(d)}")
log("\nDone.")
