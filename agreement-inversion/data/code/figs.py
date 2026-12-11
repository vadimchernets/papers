#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figures from the tables CSV this folder. Labels in English so the figures can be moved into the text."""
import os, csv, sys
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); TAB = os.path.join(ROOT, "results", "tables"); FIG = os.path.join(ROOT, "results", "figures"); os.makedirs(FIG, exist_ok=True)
BLUE, ORANGE, AQUA, YELLOW, MAG, GRAY = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#8a8981"
INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e3e2dd", "#fcfcfb"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "text.color": INK, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.axisbelow": True,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
def rd(n): return list(csv.DictReader(open(os.path.join(TAB, n))))
def fl(x):
    try: return float(x)
    except Exception: return float("nan")
def save(f, name):
    f.tight_layout(); f.savefig(os.path.join(FIG, name), dpi=180); plt.close(f); print(name)

# ---- Fig.1 predicted versus observed
C = rd("01_cells_out_of_sample.csv"); H = rd("01_heldout_cells.csv")
f, ax = plt.subplots(1, 3, figsize=(12, 4.2), sharex=True, sharey=True)
col = {"july-mid": ("Mid tier, July", GRAY), "aug-flag": ("Flagship, August", BLUE), "aug-fresh": ("Flagship, Aug fresh", YELLOW), "oct-strat": ("Flagship, Oct SimpleQA", ORANGE), "oct-hard106": ("Flagship, Oct h106", MAG), "oct-fresh": ("Flagship, Oct fresh", AQUA)}
for a, sch, tt in ((ax[0], "LOLO", "Leave one laboratory out"), (ax[1], "WS: july+august -> october", "Fit July+August, predict October")):
    for s, (lab, c) in col.items():
        R = [r for r in C if r["scheme"] == sch and r["src"] == s]
        if R: a.scatter([fl(r["ppv_model"]) for r in R], [fl(r["ppv_obs"]) for r in R], s=18, color=c, label=lab, alpha=.8, edgecolor=SURF, linewidth=.4)
    a.plot([0, 1], [0, 1], color=INK2, lw=1); a.set_title(tt); a.set_xlabel("Predicted precision of agreed answers")
hc = {"7 local, july": ("Local, July", GRAY), "ERNIE and Muse, august": ("ERNIE and Muse, August", BLUE), "one lab, october": ("Same-lab, October", ORANGE), "product facts": ("Product facts, August", AQUA)}
for s, (lab, c) in hc.items():
    R = [r for r in H if r["set"] == s]
    ax[2].scatter([fl(r["ppv_model"]) for r in R], [fl(r["ppv_obs"]) for r in R], s=18, color=c, label=lab, alpha=.85, edgecolor=SURF, linewidth=.4)
ax[2].plot([0, 1], [0, 1], color=INK2, lw=1); ax[2].set_title("Held out, constants frozen"); ax[2].set_xlabel("Predicted precision of agreed answers")
ax[0].set_ylabel("Observed precision of agreed answers")
ax[0].legend(loc="upper left", fontsize=8); ax[2].legend(loc="upper left", fontsize=8)
save(f, "fig1_formula_out_of_sample.png")

# ---- Fig.2 ladder of its own tier
R = {r["members"]: r for r in rd("07_contrast.csv") if r["part"] == "pairs"}
f, a = plt.subplots(figsize=(6.6, 4.2)); x = np.arange(1, 6)
for name, lab, c, off in (("own tier: july", "Mid tier, July", GRAY, -.08), ("own tier: august", "Flagship, August (all arms)", BLUE, 0), ("own tier: august without GPT", "Flagship, August (no Codex arm)", ORANGE, .08)):
    y = np.array([fl(R[f"{name} Q{q}"]["share"]) for q in x]); lo = np.array([fl(R[f"{name} Q{q}"]["lo"]) for q in x]); hi = np.array([fl(R[f"{name} Q{q}"]["hi"]) for q in x])
    a.errorbar(x + off, y, yerr=[y - lo, hi - y], color=c, marker="o", ms=5, lw=2, capsize=0, elinewidth=1, label=lab)
a.axhline(.5, color=INK2, lw=.8, ls="--"); a.text(5.3, .51, "0.5", color=INK2, fontsize=8)
a.set_xticks(x); a.set_xticklabels(["Q1\nhardest", "Q2", "Q3", "Q4", "Q5\neasiest"]); a.set_ylim(-.02, 1.02)
a.set_ylabel("Precision of agreed answers"); a.set_xlabel("Difficulty quintile, set by the same tier without the pair"); a.legend(loc="lower right", fontsize=8.5)
save(f, "fig2_own_tier_difficulty.png")

# ---- Fig.3 contrast on 106
Rows = rd("07_contrast.csv")
sel = [("panel", "july mid-tier", "all 3 panels", "Mid July, 3 panels"), ("panel", "august flagships", "CN (DeepSeek, Qwen, Kimi)", "Flagship Aug, CN panel"), ("panel", "august flagships", "cross-bloc (Claude, DeepSeek, Mistral)", "Flagship Aug, cross-bloc panel"), ("panel", "august flagships", "US (Claude, GPT, Gemini)", "Flagship Aug, US panel (has Codex arm)")]
L = []
for p, t, s, lab in sel:
    r = [q for q in Rows if q["part"] == p and q["tier"] == t and q["members"] == s][0]; L.append((lab, r, GRAY if "Mid" in lab else (BLUE if "Codex" in lab else ORANGE)))
for s, lab, c in (("july, all pairs", "Mid July, all pairs", GRAY), ("august, without GPT", "Flagship Aug, pairs without Codex arm", ORANGE), ("august, Claude+Gemini", "Flagship Aug, Claude + Gemini", ORANGE), ("august, only pairs with GPT", "Flagship Aug, pairs with Codex arm", BLUE), ("august, gpt-5.6-sol+fable-5", "gpt-5.6-sol + claude-fable-5", BLUE), ("october, 6.1-sol+Opus", "gpt-6.1-sol + claude-opus-5-5", BLUE), ("october, 6.1-sol+Fable", "gpt-6.1-sol + claude-fable-5-1", BLUE)):
    L.append((lab, [q for q in Rows if q["part"] == "pairs" and q["members"] == s][0], c))
f, a = plt.subplots(figsize=(8, 4.8))
for k, (lab, r, c) in enumerate(L[::-1]):
    y = fl(r["share"]); a.plot([fl(r["lo"]), fl(r["hi"])], [k, k], color=c, lw=2, solid_capstyle="round"); a.scatter([y], [k], color=c, s=40, zorder=3, edgecolor=SURF)
    a.text(1.03, k, f"{r['K']}/{r['N']}", va="center", fontsize=8.5, color=INK2)
a.set_yticks(range(len(L))); a.set_yticklabels([x[0] for x in L[::-1]], fontsize=8.5); a.set_xlim(0, 1); a.axvline(.5, color=INK2, lw=.8, ls="--")
a.set_xlabel("Precision of agreed answers on the 106 July-hardest questions, 95% interval")
a.scatter([], [], color=GRAY, label="Mid tier"); a.scatter([], [], color=ORANGE, label="Flagship, no Codex arm"); a.scatter([], [], color=BLUE, label="Flagship, with Codex arm"); a.legend(loc="lower left", bbox_to_anchor=(0.2, 0.0), fontsize=8)
save(f, "fig3_h106_contrast.png")

# ---- Fig.4 same set: wave versus arm
V = sorted(rd("11_cli_api_100.csv"), key=lambda r: fl(r["wave_accuracy"]))
f, a = plt.subplots(figsize=(6.8, 3.9))
for k, r in enumerate(V):
    c = BLUE if r["model"] == "gpt-5.6-sol" else GRAY
    a.plot([fl(r["arm_accuracy"]), fl(r["wave_accuracy"])], [k, k], color=c, lw=2)
    a.scatter([fl(r["wave_accuracy"])], [k], color=c, s=40, zorder=3); a.scatter([fl(r["arm_accuracy"])], [k], facecolor=SURF, edgecolor=c, s=40, zorder=3, linewidth=1.5)
a.set_yticks(range(len(V))); a.set_yticklabels([r["model"] for r in V], fontsize=8.5); a.set_xlim(0, 1); a.set_xlabel("Accuracy on the same 100 SimpleQA questions")
a.scatter([], [], color=INK2, label="Wave (t=0; gpt-5.6-sol via Codex client)"); a.scatter([], [], facecolor=SURF, edgecolor=INK2, label="Variance arm (t=0.7; gpt-5.6-sol via API, effort none)"); a.legend(loc="lower right", fontsize=7.5)
save(f, "fig4_channel_same_questions.png")

# ---- Fig.5 echo
E = rd("06_echo.csv"); f, ax = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True)
for a, key, lab in ((ax[0], "echo", "Gold echo on SimpleQA, all answers"), (ax[1], "echo_among_correct", "Gold echo on SimpleQA, correct answers only")):
    for r in E:
        c = BLUE if r["wave"] == "august" else ORANGE; m = "o" if r["search_possible"] == "False" else "D"
        a.scatter(fl(r[key]), fl(r["gap"]), color=c, marker=m, s=42, edgecolor=SURF)
        a.annotate(r["model"].replace("claude-", "").replace("-sol", "-sol"), (fl(r[key]), fl(r["gap"])), xytext=(4, 3), textcoords="offset points", fontsize=7, color=INK2)
    a.axhline(0, color=INK2, lw=.8); a.set_xlabel(lab)
ax[0].set_ylabel("Accuracy gap: SimpleQA minus fresh")
ax[0].scatter([], [], color=BLUE, label="August"); ax[0].scatter([], [], color=ORANGE, label="October"); ax[0].scatter([], [], color=INK2, marker="D", label="Web search not excluded"); ax[0].legend(fontsize=8, loc="upper left")
save(f, "fig5_echo_gap.png")

# ---- fig_6 TOST
T = [r for r in rd("05_tost.csv") if r["family"] in ("familiar",)]
T = [r for r in T if r["released"] in ("gpt-5.6-sol", "gpt-6.1-sol", "gpt-6-sol")]
f, a = plt.subplots(figsize=(8, .36 * len(T) + 1.3))
for k, r in enumerate(T[::-1]):
    d = fl(r["d_rel"]); c = BLUE if "established" in r["decision"] else (ORANGE if "distinct" in r["decision"] else GRAY)
    a.plot([fl(r["lo90"]), fl(r["hi90"])], [k, k], color=c, lw=2.2); a.scatter([d], [k], color=c, s=36, zorder=3, edgecolor=SURF)
a.axvspan(-.02, .02, color=GRID, alpha=.6, lw=0); a.axvline(0, color=INK2, lw=.8)
a.set_yticks(range(len(T))); a.set_yticklabels([f"{r['released']} + {r['partner'].replace('claude-','')}, {'h106' if r['set']=='h106' else 'SimpleQA'} ({r['wave'][:3]})" for r in T[::-1]], fontsize=8)
a.set_xlabel("Precision of agreed answers minus accuracy of the released model; 90% interval; band = margin of 2 points")
a.scatter([], [], color=BLUE, label="Equivalent"); a.scatter([], [], color=ORANGE, label="Different"); a.scatter([], [], color=GRAY, label="Not established"); a.legend(fontsize=8, loc="lower left")
save(f, "fig6_tost.png")

# ---- Fig.7 Regime map
M = rd("02_regime_map.csv")
f, a = plt.subplots(figsize=(7.2, 4.6))
TC = {"mid, july": ("Mid tier, July", GRAY), "local, july": ("Local, July", MAG), "flagship, august": ("Flagship, August", BLUE), "flagship, october": ("Flagship, October", ORANGE)}
seen = set()
for r in M:
    if r["arms"] != "all arms": continue
    c = None
    for k, (lab, cc) in TC.items():
        if r["tier"] == k: c = cc; L_ = lab
    if r["tier"].startswith("mixed"): c = AQUA; L_ = "Product facts, August"
    if r["difficulty"] == "whole set" and "SimpleQA" in r["set"] and "july" not in r["tier"] and False: continue
    mk = {"fresh_100": "*", "product 267": "s", "hard 106": "^"}.get(r["set"], "^" if r["difficulty"] == "h106" else "o")
    a.scatter(fl(r["acc_released"]), fl(r["ppv"]), color=c, marker=mk, s=70 if mk == "*" else 34, edgecolor=SURF, linewidth=.5, label=L_ if L_ not in seen else None); seen.add(L_)
a.plot([0, 1], [0, 1], color=INK2, lw=1); a.axhline(.5, color=INK2, lw=.7, ls="--")
a.set_xlabel("Accuracy of the released model, pooled over cross-lab pairs"); a.set_ylabel("Precision of agreed answers"); a.set_xlim(0, 1); a.set_ylim(-.02, 1.02)
for m_, l_ in (("o", "SimpleQA band"), ("^", "h106"), ("*", "Fresh-100"), ("s", "Product facts")): a.scatter([], [], color=INK2, marker=m_, label=l_)
a.legend(fontsize=8, loc="lower right")
save(f, "fig7_regime_map.png")
print("Done.")
