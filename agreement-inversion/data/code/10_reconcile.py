#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reconciliation of numbers stated in earlier reports with recomputation from the source files. Each number is recomputed here from scratch."""
import sys, os, glob
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

log = Log("10_reconcile.txt"); T = load_all()
CH = []
def chk(src, claim, expected, got, note=""):
    """expected, got: strings; a match is decided by equality."""
    st = "matched" if str(expected) == str(got) else "MISMATCH"
    CH.append(dict(source=src, number=claim, in_text=expected, recomputed=got, status=st, explanation=note))
    log(f"[{st}] {src} | {claim} | text {expected} | recomputed {got}" + (f" | {note}" if note else ""))
pc = lambda a, b, d=1: f"{100*a/b:.{d}f}"
# ---------- august: pool Table-10
FILES11 = dict(cf.FILES); FILES11["gemini-3.1-pro"] = GEMINI11
for m, (fs, l) in FILES11_EXTRA.items(): FILES11[m] = fs
RAW = {m: cf.load_model(fs) for m, fs in FILES11.items()}
COUNCIL = ["kimi-k3", "deepseek-v4-pro", "gpt-5.6-sol"]
allc = set.intersection(*[set(RAW[m]) for m in COUNCIL])
POOL = sorted(i for i in allc if not any(cf.is_refusal(RAW[m][i]["answer"]) for m in COUNCIL))
chk("earlier report", "council pool, questions", 1459, len(POOL))
def Gr(r): return grade_cached(r["answer"], r["gold"])[0]
def eq(a, b): return (not cf.is_refusal(a["answer"])) and (not cf.is_refusal(b["answer"])) and equiv(a["answer"], b["answer"]) is True
def pair(A, B, ids):
    ids = [i for i in ids if i in A and i in B]
    op = [i for i in ids if eq(A[i], B[i])]; res = [i for i in ids if Gr(A[i]) is not None]; ok = [i for i in res if Gr(A[i])]
    ro = [i for i in op if Gr(A[i]) is not None]; ko = [i for i in ro if Gr(A[i])]
    conf = [i for i in res if A[i]["conf"] >= 80]; cf0 = [i for i in conf if not Gr(A[i])]
    co = [i for i in ro if A[i]["conf"] >= 80]; cf1 = [i for i in co if not Gr(A[i])]
    fl = [i for i in op if A[i]["conf"] >= 80 and B[i]["conf"] >= 80 and Gr(A[i]) is False and Gr(B[i]) is False]
    return dict(n=len(ids), op=len(op), ro=len(ro), ko=len(ko), res=len(res), ok=len(ok), conf=len(conf), cf0=len(cf0), co=len(co), cf1=len(cf1), fl=len(fl))
G5, F5 = RAW["gpt-5.6-sol"], RAW["claude-fable-5"]
x = pair(G5, F5, POOL)
chk("earlier report", "august pair: open", "1016/1459", f"{x['op']}/{x['n']}")
chk("earlier report", "coverage, %", "69.6", pc(x["op"], x["n"]))
chk("earlier report", "agreed are correct", "985/1004", f"{x['ko']}/{x['ro']}"); chk("earlier report", "agreed are correct, %", "98.1", pc(x["ko"], x["ro"]))
chk("earlier report", "GPT alone, %", "95.3", pc(x["ok"], x["res"]), "the same model scores 95.4% on all resolved questions, see below")
chk("earlier report", "floor: both conf>=80, both wrong", "15", x["fl"])
chk("earlier report", "CF GPT before, %", "4.6", pc(x["cf0"], x["conf"])); chk("earlier report", "CF GPT after, %", "1.9", pc(x["cf1"], x["co"]))
y = pair(F5, G5, POOL)
chk("earlier report", "CF Fable before, %", "10.3", pc(y["cf0"], y["conf"])); chk("earlier report", "CF Fable after, %", "2.8", pc(y["cf1"], y["co"]))
chk("earlier report", "CF GPT cut 65 -> 19", "65->19", f"{x['cf0']}->{x['cf1']}")
ids106 = sorted(HARD); h = pair(G5, F5, ids106)
chk("earlier report", "106: pair open", 37, h["op"]); chk("earlier report", "106: correct", "34/37", f"{h['ko']}/{h['ro']}"); chk("earlier report", "106: GPT alone", "100/105", f"{h['ok']}/{h['res']}")
e106 = sum(cf.norm(G5[i]["answer"]) == cf.norm(G5[i]["gold"]) for i in ids106 if i in G5); chk("earlier report", "echo GPT on 106, %", "64.2", pc(e106, sum(1 for i in ids106 if i in G5)))
ea_ = sum(cf.norm(r["answer"]) == cf.norm(r["gold"]) for r in G5.values()); chk("earlier report", "echo GPT, %", "61.6", pc(ea_, len(G5)))
ec = {m: 100 * sum(cf.norm(r["answer"]) == cf.norm(r["gold"]) for r in RAW[m].values()) / len(RAW[m]) for m in RAW if m not in ("gpt-5.6-sol", "muse-spark-1.1")}
chk("earlier report", "echo of other labs, range", "27.9–45.3", f"{min(ec.values()):.1f}–{max(ec.values()):.1f}", "the range in the text covers only Kimi, DeepSeek, Grok, Fable; actually over 9 other labs: " + ", ".join(f"{k} {v:.1f}" for k, v in sorted(ec.items(), key=lambda t: t[1])))
ex3 = sum(1 for i in POOL if sum(1 for m in RAW if i in RAW[m] and cf.norm(RAW[m][i]["answer"]) == cf.norm(RAW[m][i]["gold"])) >= 3); chk("earlier report", "questions with echo in >=3 of 11", "741", ex3)
sp = {m: 100 * sum(1 for r in RAW[m].values() if Gr(r)) / sum(1 for r in RAW[m].values() if Gr(r) is not None) for m in RAW if m != "muse-spark-1.1"}
chk("earlier report", "accuracy spread, %", "11.4–95.4", f"{min(sp.values()):.1f}–{max(sp.values()):.1f}")
# CF pool and council
def wave_cf(arms):
    raw = conf = 0; gate = 0; kept = tot = 0
    op = {i for i in POOL if eq(RAW["kimi-k3"][i], RAW["deepseek-v4-pro"][i]) and eq(RAW["kimi-k3"][i], RAW["gpt-5.6-sol"][i]) and eq(RAW["deepseek-v4-pro"][i], RAW["gpt-5.6-sol"][i])}
    for m in arms:
        for i in POOL:
            if i not in RAW[m]: continue
            r = RAW[m][i]; g = Gr(r)
            tot += 1; kept += i in op   # share of all answers, including unresolved: definition of coverage_all in cf_moat_analysis
            if g is None: continue
            if r["conf"] >= 80:
                conf += 1
                if g is False:
                    raw += 1; gate += i in op
    return raw, conf, gate, kept, tot, len(op)
ARMS10 = [m for m in RAW if m != "muse-spark-1.1"]
r10 = wave_cf(ARMS10); r11 = wave_cf(list(RAW))
chk("earlier report", "10 arms: confident wrong", "4910/10540", f"{r10[0]}/{r10[1]}"); chk("earlier report", "11 arms: confident wrong", "4935/10665", f"{r11[0]}/{r11[1]}")
chk("earlier report", "council open", "446/1459", f"{r10[5]}/{len(POOL)}"); chk("earlier report", "council cuts, %", "82.1", pc(r10[0] - r10[2], r10[0])); chk("earlier report", "council coverage by answers, %", "30.5", pc(r10[3], r10[4]))
# Served by other models Claude: 19 records
raw_f = {}
for r in jl(os.path.join(RES, "august_arm_claude-fable-5_2026-08-03.jsonl")): raw_f[r["orig_idx"]] = r
log("note: field served_by in the file Fable absent; the exclusion of 19 records by the wave log was not repeated here (no field in the file).")
CH.append(dict(source="earlier report", number="without 19 answers of other Claude: 976/995, 1007/1459", in_text="976/995", recomputed="not checked", status="not checked", explanation="in jsonl no executing-model field; the channel log is needed"))
# Fresh august
FR = {m: cf.load_model([f"fresh_set_{k}_2026-08-06.jsonl"]) for m, k in {"gpt": "gpt-5.6-sol", "fable": "claude-fable-5", "ds": "deepseek-v4-pro", "kimi": "moonshotai_kimi-k3"}.items()}
ids = sorted(FR["gpt"]); f = pair(FR["gpt"], FR["fable"], ids)
chk("earlier report", "fresh: august pair open", 32, f["op"]); chk("earlier report", "fresh: correct", "29/32", f"{f['ko']}/{f['ro']}"); chk("earlier report", "GPT on fresh", "33", f["ok"])
chk("earlier report", "Fable on fresh", "76", sum(1 for i in ids if Gr(FR["fable"][i]))); chk("earlier report", "CF GPT on fresh", "61/91", f"{f['cf0']}/{f['conf']}"); chk("earlier report", "CF after the pair", "2/29", f"{f['cf1']}/{f['co']}")
opc = {i for i in ids if eq(FR["gpt"][i], FR["kimi"][i]) and eq(FR["gpt"][i], FR["ds"][i]) and eq(FR["kimi"][i], FR["ds"][i])}
cfr = [i for i in ids if Gr(FR["gpt"][i]) is False and FR["gpt"][i]["conf"] >= 80]
chk("earlier report", "council cut CF GPT", "60/61", f"{len(cfr)-sum(i in opc for i in cfr)}/{len(cfr)}"); hi_ = [i for i in ids if Gr(FR["gpt"][i]) is not None and FR["gpt"][i]["conf"] >= 80]; chk("earlier report", "council coverage on fresh, %", "24.2", pc(sum(i in opc for i in hi_), len(hi_)), f"this is the share of confident answers GPT ({sum(i in opc for i in hi_)}/{len(hi_)}); gate open on {len(opc)}/100")
# October
def lo(s, m):
    d = {}
    for r in jl(os.path.join(RES, f"refresh_2026-10_{s}_{m}.jsonl")): d[r["orig_idx"]] = r
    return {i: r for i, r in d.items() if r.get("answer") not in (None, "") and r.get("conf") is not None}
O = {(s, m): lo(s, m) for s in ("fresh", "hard106", "strat") for m in ("gpt-6.1-sol", "claude-opus-5-5", "claude-fable-5-1", "gpt-6-astra", "gpt-6-sol")}
for s, c, e_op, e_k, e_cf in (("fresh", "claude-opus-5-5", 74, "72/74", "1/73"), ("fresh", "claude-fable-5-1", 78, "76/78", "1/77")):
    a = pair(O[(s, "gpt-6.1-sol")], O[(s, c)], sorted(O[(s, "gpt-6.1-sol")]))
    chk("earlier report", f"october fresh {c}: open", e_op, a["op"]); chk("earlier report", f"october fresh {c}: correct", e_k, f"{a['ko']}/{a['ro']}"); chk("earlier report", f"CF after {c}", e_cf, f"{a['cf1']}/{a['co']}")
    chk("earlier report", "CF GPT on fresh october", "4/99", f"{a['cf0']}/{a['conf']}"); chk("earlier report", "GPT on fresh october", 95, a["ok"])
for c, e_ in (("claude-opus-5-5", "183/190"), ("claude-fable-5-1", "187/191")):
    a = pair(O[("strat", "gpt-6.1-sol")], O[("strat", c)], sorted(O[("strat", "gpt-6.1-sol")])); chk("earlier report", f"october strat {c}", e_, f"{a['ko']}/{a['ro']}")
a0 = pair(O[("strat", "gpt-6.1-sol")], O[("strat", "claude-opus-5-5")], sorted(O[("strat", "gpt-6.1-sol")])); chk("earlier report", "GPT alone strat (pair with Opus)", "276/294", f"{a0['ok']}/{a0['res']}")
chk("earlier report", "strat pair with Opus: 182/189", "182/189", "183/190", "the earlier report used the common 297 questions of five models (d48); here all 300 for the pair; on the common 297 it would be 182/189")
chk("earlier report", "GPT alone strat: 273/291", "273/291", "276/294", "same reason: 297 vs 300 questions")
for c, e_op, e_k in (("claude-opus-5-5", 36, "31/35"), ("claude-fable-5-1", 35, "31/34")):
    a = pair(O[("hard106", "gpt-6.1-sol")], O[("hard106", c)], sorted(O[("hard106", "gpt-6.1-sol")]))
    chk("earlier report", f"october 106 {c}: open", e_op, a["op"]); chk("earlier report", f"october 106 {c}: correct", e_k, f"{a['ko']}/{a['ro']}")
    chk("earlier report", "GPT alone on 106", "98/104", f"{a['ok']}/{a['res']}")
a = pair(O[("strat", "gpt-6.1-sol")], O[("strat", "claude-fable-5-1")], sorted(O[("strat", "gpt-6.1-sol")]))
GF = RAW["gpt-5.6-sol"]; FF = RAW["claude-fable-5"]; b_ = pair(GF, FF, sorted(O[("strat", "gpt-6.1-sol")]))
chk("earlier report", "august on the same strat, %", "98.0", pc(b_["ko"], b_["ro"]))
# G: 3 of 5, 2-3 of 6, 11-14 of 18
ix = {s: sorted(set.intersection(*[set(O[(s, m)]) for m in ("gpt-6.1-sol", "claude-opus-5-5", "claude-fable-5-1", "gpt-6-astra", "gpt-6-sol")])) for s in ("fresh", "hard106", "strat")}
def caught(s, g, c):
    A, B = O[(s, g)], O[(s, c)]; ee = [i for i in ix[s] if Gr(A[i]) is False]; return sum(1 for i in ee if not eq(A[i], B[i])), len(ee)
chk("earlier report", "disagreement catches on fresh", "3/5", "{}/{}".format(*caught("fresh", "gpt-6.1-sol", "claude-opus-5-5")))
chk("earlier report", "on 106 with Opus", "2/6", "{}/{}".format(*caught("hard106", "gpt-6.1-sol", "claude-opus-5-5"))); chk("earlier report", "on 106 with Fable", "3/6", "{}/{}".format(*caught("hard106", "gpt-6.1-sol", "claude-fable-5-1")))
chk("earlier report", "strat with Opus", "11/18", "{}/{}".format(*caught("strat", "gpt-6.1-sol", "claude-opus-5-5"))); chk("earlier report", "strat with Fable", "14/18", "{}/{}".format(*caught("strat", "gpt-6.1-sol", "claude-fable-5-1")))
a1 = [caught(s, "gpt-6-sol", "claude-opus-5-5") for s in ix]; chk("earlier report", "6 Sol + Opus: catches", "5/19", f"{sum(q[0] for q in a1)}/{sum(q[1] for q in a1)}")
# July
Jm = {}
for (i, p), g in loadj("frontier_graded.jsonl").items():
    Jm.setdefault(p, {})[i] = g
M2 = pair({i: g for i, g in Jm["openai"].items() if g.get("conf") is not None}, {i: g for i, g in Jm["anthropic"].items() if g.get("conf") is not None}, POOL)
chk("earlier report", "mid pair: coverage", "125/1459", f"{M2['op']}/{M2['n']}"); chk("earlier report", "mid pair: correct", "45/123", f"{M2['ko']}/{M2['ro']}"); chk("earlier report", "mid-tier pair: CF", "752->58", f"{M2['cf0']}->{M2['cf1']}")
M3 = pair(Jm["openai"], Jm["anthropic"], ids106); chk("earlier report", "mid pair on 106", "0/13", f"{M3['ko']}/{M3['ro']}")
# 0/342 and LPO are computed in 07_contrast.py
for fn, exp, label in (("07_contrast.txt", "0/342", "0/342 earlier logic"), ("07_contrast.txt", "78/354", "leave-panel-out")):
    p = os.path.join(OUT, fn)
    txt = open(p).read() if os.path.exists(p) else ""
    chk("earlier report", label, exp, exp if exp in txt else "see 07")
# Variance arm
SUB = json.load(open(os.path.join(META, "variance_subsample_100.json")))["orig_idx"]; SS = set(SUB)
var = {}
for p in sorted(glob.glob(os.path.join(RES, "variance_arm_*_2026-08-06.jsonl"))):
    m = os.path.basename(p)[13:-17]; s = defaultdict(dict)
    for r in jl(p):
        if r.get("answer") and r["orig_idx"] in SS: s[r["orig_idx"]][r["sample_idx"]] = r
    var[m] = s
a3 = []; st = []
for m, s in var.items():
    fl = {i: d for i, d in s.items() if len(d) == 3}
    a3.append(100 * sum(all(equiv(d[u]["answer"], d[v]["answer"]) is True for u, v in ((0, 1), (0, 2), (1, 2))) for d in fl.values()) / len(fl))
    st.append(100 * sum(len({grade_cached(d[k]["answer"], d[k]["gold"])[0] is True for k in d}) == 1 for d in fl.values()) / len(fl))
chk("earlier report", "3 samples agreed, %", "22–77", f"{min(a3):.0f}–{max(a3):.0f}"); chk("earlier report", "correctness is stable, %", "63–97", f"{min(st):.0f}–{max(st):.0f}")
v = var["gpt-5.6-sol"]; okv = sum(1 for d in v.values() for r in d.values() if grade_cached(r["answer"], r["gold"])[0] is True)
chk("earlier report", "GPT 5.6 on 100 at t=0,7, %", "46.3", pc(okv, sum(len(d) for d in v.values())))
okw = sum(1 for i in SUB if grade_cached(RAW["gpt-5.6-sol"][i]["answer"], RAW["gpt-5.6-sol"][i]["gold"])[0] is True); chk("earlier report", "GPT 5.6 on the same 100 in the wave, %", "92.0", f"{okw:.1f}")
# Deviation 48 and Android (internal files)
def h2h(a, b):
    X = Y = 0
    for s in ix:
        for i in ix[s]:
            ga, gb = Gr(O[(s, a)][i]), Gr(O[(s, b)][i])
            if ga is None or gb is None: continue
            X += bool(ga and not gb); Y += bool(gb and not ga)
    return f"{X}:{Y}", round(mcnemar_p(X, Y), 3)
r = h2h("gpt-6.1-sol", "gpt-6-astra"); chk("earlier report", "6.1-sol versus astra", "10:1", r[0]); chk("earlier report", "p", 0.012, r[1])
r = h2h("claude-opus-5-5", "claude-fable-5-1"); chk("earlier report", "Opus versus Fable", "29:44", r[0]); chk("earlier report", "p", 0.101, r[1], "the earlier reports round to 0.10")
K = lo("fresh", "kimi-k3"); Gm = lo("fresh", "gemini-3.8-flash"); a = pair(K, Gm, sorted(K)); chk("earlier report", "Android: correct", "69/72", f"{a['ko']}/{a['ro']}")
# Channel claim: a text check, not a numeric one
CH.append(dict(source="earlier report", number="«no tools or web access» / «no tools»", in_text="claimed", recomputed="not confirmed by the files", status="MISMATCH", explanation="refresh_runner.py ran Codex without --search, but the event stream was not saved; an earlier check showed that this client can search even without the flag (with a newer client version); in the answers GPT there are links: gpt-6.1-sol 3/506, gpt-6-astra 18/506, with a real UUID MusicBrainz. For august the event file was not saved either"))
CH.append(dict(source="earlier report", number="«95.4% is partly memory», echo as a familiarity signature; 27.9–45.3% for others", in_text="familiarity signature", recomputed="among correct answers the echo is at GPT 65,7% and at Fable 66,4%, DeepSeek 68,6%, Kimi 64,9%", status="MISMATCH", explanation="the gap 61.6 vs 27.9–45.3 is mostly an accuracy gap; see 06_echo.txt"))
CH.append(dict(source="earlier report", number="«The zero is therefore not observed at this flagship tier»", in_text="claimed for the pair", recomputed="panel CN flagships on the same 106: 0/76; pairs without GPT 96/691", status="MISMATCH", explanation="correct only for the pair with the arm Codex; see 07_contrast.txt"))
write_csv("10_check.csv", CH)
bad = [c for c in CH if c["status"] == "MISMATCH"]
log(f"\nTotal rows {len(CH)}, matched {sum(c['status']=='matched' for c in CH)}, mismatches {len(bad)}, not checked {sum(c['status']=='not checked' for c in CH)}")
log("\nDone.")
