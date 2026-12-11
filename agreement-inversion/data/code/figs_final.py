#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final figures A-F of the paper. Reads only the tables of this folder (tables/*.csv) and three summary lines from out/*.txt
(HELM, LiveBench, MMLU: for them there is no csv with intervals). No model calls, nothing is recomputed from raw answers.
One accent #1a4d8f, the rest black and gray; distinction by fill and marker shape, readable in b/w. Labels in English.
Output: results/figures/figA..figF.png (300 dpi) and figs_final_values.json (numbers that appear on the figures, for the check script)."""
import os, csv, re, json, sys
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); TAB = os.path.join(ROOT, "results", "tables"); OUT = os.path.join(ROOT, "results", "logs")
FIG = os.path.join(ROOT, "results", "figures"); os.makedirs(FIG, exist_ok=True)
ACC, INK, MID, LIGHT = "#1a4d8f", "#111111", "#6b6b6b", "#c9c9c9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 6.6, "axes.labelsize": 6.8, "axes.titlesize": 7.2, "axes.titleweight": "bold",
                     "xtick.labelsize": 6.2, "ytick.labelsize": 6.2, "legend.fontsize": 6.0, "axes.linewidth": .6, "xtick.major.width": .5, "ytick.major.width": .5,
                     "xtick.major.size": 2.2, "ytick.major.size": 2.2, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
                     "legend.frameon": False, "figure.dpi": 100, "savefig.dpi": 300, "text.color": INK, "axes.edgecolor": INK, "axes.labelcolor": INK})
W1, W2 = 3.3, 6.9   # column and page width ICML, inches
VAL = {}

def rd(n): return list(csv.DictReader(open(os.path.join(TAB, n), encoding="utf-8")))
def fl(x):
    try: return float(x)
    except Exception: return float("nan")
def save(f, name):
    f.savefig(os.path.join(FIG, name), bbox_inches="tight", pad_inches=0.03); plt.close(f); print(name)
def panel_tag(a, t): pass
def pct(x): return f"{100*x:.1f}"

# ---------------------------------------------------------------- Fig A
def fig_A():
    R = {r["members"]: r for r in rd("07_contrast.csv") if r["part"] == "pairs"}
    f, (a, b) = plt.subplots(1, 2, figsize=(W2, 2.4), gridspec_kw={"wspace": .22})
    xs = np.linspace(.5, 1, 100)
    for ax in (a, b):
        ax.plot([0, 1], [0, 1], color=LIGHT, lw=.7, ls="--", zorder=1)
        ax.plot(xs, 2 - 1 / xs, color=MID, lw=.7, ls=":", zorder=1)
        ax.axhline(.5, color=LIGHT, lw=.5, zorder=0)
        ax.set_xlim(0, 1.02); ax.set_ylim(-.03, 1.03)
        ax.set_xticks(np.arange(0, 1.01, .2)); ax.set_yticks(np.arange(0, 1.01, .25))
        ax.set_xlabel("Accuracy of the released model on the cell"); ax.set_aspect("auto")
    a.set_ylabel("Precision of agreed answers")
    # (a) quantiles of its own tier
    ser = (("own tier: july", "Mid tier, July", MID, "o", "none"), ("own tier: august without GPT", "Flagship, August", ACC, "o", ACC))
    for name, lab, c, mk, fc in ser:
        pts = [R[f"{name} Q{q}"] for q in range(1, 6)]
        x = np.array([fl(p["accuracy"]) for p in pts]); y = np.array([fl(p["share"]) for p in pts]); lo = np.array([fl(p["lo"]) for p in pts]); hi = np.array([fl(p["hi"]) for p in pts])
        dx = -.006 if "july" in name else .006
        a.errorbar(x + dx, y, yerr=[y - lo, hi - y], fmt="none", ecolor=c, elinewidth=.7, capsize=0, zorder=2)
        a.plot(x + dx, y, color=c, lw=.7, zorder=2)
        a.scatter(x + dx, y, s=17, marker=mk, facecolor=fc if fc != "none" else "white", edgecolor=c, linewidth=.9, zorder=3, label=lab)
        VAL.setdefault("A_quintiles", {})[lab] = [[round(float(u), 4) for u in x], [round(float(u), 4) for u in y], [round(float(u), 4) for u in lo], [round(float(u), 4) for u in hi]]
    a.text(.33, .13, "hardest quintile\n17.3 July, 15.5 August", fontsize=5.8, color=INK, ha="left", va="center")
    a.annotate("", xy=(.18, .17), xytext=(.325, .13), arrowprops=dict(arrowstyle="-", lw=.4, color=MID))
    a.text(.985, .43, "bound 2 − 1/a\n(equal accuracies a)", fontsize=5.6, color=MID, ha="right", va="top")
    a.legend(loc="upper left", handletextpad=.3, borderaxespad=.1)
    a.set_title("(a) Quintiles of difficulty, set within each tier", loc="left", fontsize=6.8, pad=4)
    # (b) map of all cells
    M = rd("02_regime_map.csv"); P = rd("02_anchor_pairs.csv")
    for r in P:
        o = fl(r["solo_resolved"]);
        if fl(r["open"]) >= 20 and o > 0: b.scatter(fl(r["solo_correct"]) / o, fl(r["K"]) / fl(r["O"]), s=5, color=LIGHT, zorder=1, linewidth=0)
    def cell_set():
        for r in M:
            t, s, d, arms = r["tier"], r["set"], r["difficulty"], r["arms"]
            if d == "whole set" and s == "SimpleQA" and not t.startswith("flagship, august"): pass
            yield r
    groups = (("Mid tier, July", lambda r: r["tier"] == "mid, july", MID, "o", "white"), ("Local, July", lambda r: r["tier"] == "local, july", MID, "s", "white"),
              ("Flagship, August", lambda r: r["tier"] == "flagship, august" and r["set"] == "SimpleQA" and r["arms"].startswith("without"), ACC, "o", ACC),
              ("Flagship, October", lambda r: r["tier"] == "flagship, october" and r["set"] != "fresh_100", ACC, "s", "white"),
              ("Fresh and product facts", lambda r: r["set"] in ("fresh_100", "product 267") and (r["arms"].startswith("without") or r["tier"] != "mixed, august (Opus, GPT-5.4, Grok, qwen-plus, glm-4.5, mistral-small)") and r["difficulty"] == "whole set", INK, "^", INK))
    cells = []
    for lab, fn, c, mk, fc in groups:
        sel = [r for r in M if fn(r) and fl(r["O"]) >= 20]
        if lab.startswith("Fresh"): sel = [r for r in sel if not (r["set"] == "product 267" and not r["arms"].startswith("without"))]
        x = np.array([fl(r["acc_released"]) for r in sel]); y = np.array([fl(r["ppv"]) for r in sel]); lo = np.array([fl(r["ppv_lo"]) for r in sel]); hi = np.array([fl(r["ppv_hi"]) for r in sel])
        b.errorbar(x, y, yerr=[y - lo, hi - y], fmt="none", ecolor=c, elinewidth=.5, capsize=0, alpha=.6, zorder=2)
        b.scatter(x, y, s=15, marker=mk, facecolor=fc, edgecolor=c, linewidth=.8, zorder=3, label=lab)
        for r, xi, yi in zip(sel, x, y):
            cells.append((lab, r["set"], r["difficulty"], round(float(xi), 4), round(float(yi), 4), int(float(r["K"])), int(float(r["O"]))))
            if r["difficulty"] == "h106" and lab != "Local, July": b.annotate("106", (xi, yi), xytext=(3.5, -7), textcoords="offset points", fontsize=5.4, color=c, zorder=4)
    VAL["A_cells"] = cells
    b.legend(loc="lower right", handletextpad=.2, borderaxespad=.1, labelspacing=.25)
    b.set_title("(b) Every band of every tier; grey dots are single pairs", loc="left", fontsize=6.8, pad=4)
    panel_tag(a, "a"); panel_tag(b, "b")
    save(f, "figA.png")

# ---------------------------------------------------------------- Fig B
def fig_B():
    V = rd("12_second_lab_variants.csv"); T = {(r["released"], r["partner"]): r for r in rd("03_lab_pairs.csv") if r["set"] == "all 3 sets"}
    f, (a, b) = plt.subplots(1, 2, figsize=(W2, 2.7), gridspec_kw={"width_ratios": [1, 1.3], "wspace": .62})
    # (a) plane reach x caught errors, partners gpt-6.1-sol
    parts = (("gpt-6-astra", "same"), ("gpt-6-sol", "same"), ("claude-opus-5-5", "other"), ("claude-fable-5-1", "other"))
    pts = {}
    for p, kind in parts:
        r = T[("gpt-6.1-sol", p)]; v = [x for x in V if x["label"] == "anchor: release GPT, 503" and x["release"] == "gpt-6.1-sol" and x["other"] == ("claude-opus-5-5" if p in ("gpt-6-astra", "gpt-6-sol") else p) and x["same"] == (p if kind == "same" else "gpt-6-astra")]
        pts[p] = r
    cov = lambda r: 100 * fl(r["coverage"]); cau = lambda r: 100 * fl(r["caught"]) / fl(r["errors"])
    for p, kind in parts:
        r = pts[p]; c = ACC if kind == "other" else INK
        a.errorbar(cov(r), cau(r), yerr=[[cau(r) - 100 * fl(r["caught_lo"])], [100 * fl(r["caught_hi"]) - cau(r)]], xerr=[[cov(r) - 100 * fl(r["cov_lo"])], [100 * fl(r["cov_hi"]) - cov(r)]], fmt="none", ecolor=c, elinewidth=.6, capsize=0, zorder=2)
        a.scatter(cov(r), cau(r), s=24, marker="o" if kind == "other" else "s", facecolor=c if kind == "other" else "white", edgecolor=c, linewidth=.9, zorder=3)
        VAL.setdefault("B_a", {})[p] = [round(cov(r), 1), round(cau(r), 1), r["caught"], r["errors"]]
    off = {"gpt-6-astra": (-5, -2, "right"), "gpt-6-sol": (-5, -2, "right"), "claude-opus-5-5": (6, -8, "left"), "claude-fable-5-1": (7, 2, "left")}
    for p, (dx, dy, ha) in off.items():
        r = pts[p]; a.annotate(p.replace("claude-", "").replace("gpt-", ""), (cov(r), cau(r)), xytext=(dx, dy), textcoords="offset points", fontsize=5.8, ha=ha)
    # confidence-thinning arrows: from measured to equal reach (the same 29 errors)
    for p in ("gpt-6-astra", "gpt-6-sol"):
        q = "claude-opus-5-5"; v = [x for x in V if x["label"] == "anchor: release GPT, 503" and x["release"] == "gpt-6.1-sol" and x["same"] == p and x["other"] == q][0]
        r = pts[p]; x1 = 100 * fl(v["eq_open"]) / 503; y1 = 100 * fl(v["eq_caught_same"]) / fl(v["errors"])
        a.annotate("", xy=(x1, y1), xytext=(cov(r), cau(r)), arrowprops=dict(arrowstyle="-|>", lw=.6, color=MID, ls=(0, (2, 1.5)), shrinkA=3, shrinkB=2, mutation_scale=6), zorder=1)
        a.scatter(x1, y1, s=14, marker="s", facecolor=MID, edgecolor=MID, zorder=3)
        VAL.setdefault("B_a_thinned", {})[p] = [round(x1, 1), round(y1, 1), v["eq_caught_same"], v["errors"], v["eq_open"]]
    a.text(80, 74, "same laboratory\nthinned by confidence\nto 60% coverage", fontsize=5.2, color=MID, ha="center")
    a.set_xlim(40, 102); a.set_ylim(-5, 100); a.set_xlabel("Coverage, % of 503 questions"); a.set_ylabel("Errors of gpt-6.1-sol caught, % of 29")
    a.set_title("(a) One released model, four partners", loc="left", fontsize=6.8, pad=4)
    a.scatter([], [], s=24, marker="s", facecolor="white", edgecolor=INK, label="same laboratory"); a.scatter([], [], s=24, marker="o", facecolor=ACC, edgecolor=ACC, label="other laboratory")
    a.legend(loc="lower left", bbox_to_anchor=(0.0, 0.0), handletextpad=.2, borderaxespad=0, labelspacing=.25)
    # (b) 12 rows of Table 3: difference in caught, as measured and at equal reach
    def row(label, rel, same, other, setname, group):
        v = [x for x in V if x["release"] == rel and x["same"] == same and x["other"] == other and x["label"].endswith(setname)]
        return (label, group, v[0])
    G, C, N, Au = "GPT released, 503", "Claude released, 503", "No GPT, fresh 100", "No GPT, August partner"
    rows = [row("astra / fable", "gpt-6.1-sol", "gpt-6-astra", "claude-fable-5-1", "503", G), row("astra / opus", "gpt-6.1-sol", "gpt-6-astra", "claude-opus-5-5", "503", G),
            row("sol / fable", "gpt-6.1-sol", "gpt-6-sol", "claude-fable-5-1", "503", G), row("sol / opus", "gpt-6.1-sol", "gpt-6-sol", "claude-opus-5-5", "503", G),
            row("fable-5-1: opus / gpt-6.1", "claude-fable-5-1", "claude-opus-5-5", "gpt-6.1-sol", "503", C), row("opus-5-5: fable / gpt-6.1", "claude-opus-5-5", "claude-fable-5-1", "gpt-6.1-sol", "503", C),
            row("fable: opus / kimi", "claude-fable-5-1", "claude-opus-5-5", "kimi-k3", "fresh", N), row("fable: opus / gemini-flash", "claude-fable-5-1", "claude-opus-5-5", "gemini-3.8-flash", "fresh", N),
            row("opus: fable / kimi", "claude-opus-5-5", "claude-fable-5-1", "kimi-k3", "fresh", N), row("opus: fable / gemini-flash", "claude-opus-5-5", "claude-fable-5-1", "gemini-3.8-flash", "fresh", N),
            row("fable: opus / gemini-3.1", "claude-fable-5-1", "claude-opus-5-5", "gemini-3.1-pro", "august partner", Au), row("opus: fable / gemini-3.1", "claude-opus-5-5", "claude-fable-5-1", "gemini-3.1-pro", "august partner", Au)]
    VAL["B_b"] = []
    n = len(rows); ys = []; y = 0; last = None
    for lab, g, v in rows:
        if last is not None and g != last: y += .7
        ys.append(y); y += 1; last = g
    for (lab, g, v), yy in zip(rows, ys):
        d0 = 100 * fl(v["d_caught"]); d1 = 100 * fl(v["eq_d"]); lo = 100 * fl(v["eq_d_lo"]); hi = 100 * fl(v["eq_d_hi"])
        # sign: in the file same minus other; on the axis: other minus same (positive favors the other lab)
        d0, d1, lo, hi = -d0, -d1, -hi, -lo
        b.plot([d0, d1], [yy, yy], color=LIGHT, lw=.8, zorder=1)
        b.plot([lo, hi], [yy, yy], color=ACC, lw=.9, zorder=2)
        b.scatter(d0, yy, s=16, marker="o", facecolor="white", edgecolor=INK, linewidth=.8, zorder=3)
        b.scatter(d1, yy, s=16, marker="o", facecolor=ACC, edgecolor=ACC, zorder=4)
        VAL["B_b"].append([lab, round(d0, 1), round(d1, 1), round(lo, 1), round(hi, 1), v["caught_same"] + "/" + v["errors"], v["caught_other"] + "/" + v["errors"], v["eq_caught_same"]])
    b.set_yticks(ys); b.set_yticklabels([r[0] for r in rows], fontsize=5.5); b.axvline(0, color=INK, lw=.6, zorder=0)
    b.set_xlim(-38, 68)
    b.set_xlabel("Errors caught: other minus same lab., points\n(right of zero favours the other laboratory)")
    b.set_title("(b) Twelve comparisons", loc="left", fontsize=6.8, pad=4)
    gstart = {}
    for (lab, g, v), yy in zip(rows, ys): gstart.setdefault(g, [yy, yy]); gstart[g][1] = yy
    for g, (y0, y1) in gstart.items(): b.text(-37, y0 - .55, g, fontsize=5.3, color=MID, ha="left", va="center", style="italic")
    b.set_ylim(ys[-1] + .6, -1.1)
    b.scatter([], [], s=16, marker="o", facecolor="white", edgecolor=INK, label="as measured"); b.scatter([], [], s=16, marker="o", facecolor=ACC, edgecolor=ACC, label="equal coverage (95%)")
    b.legend(loc="center right", bbox_to_anchor=(1.0, .545), handletextpad=.2, borderaxespad=0, labelspacing=.25)
    panel_tag(a, "a"); panel_tag(b, "b")
    save(f, "figB.png")

# ---------------------------------------------------------------- Fig C
def fig_C():
    R = sorted(rd("11_cli_api_100.csv"), key=lambda r: fl(r["arm_accuracy"]))
    f, (a, b) = plt.subplots(1, 2, figsize=(W1, 2.35), sharey=True, gridspec_kw={"wspace": .1})
    ys = np.arange(len(R)); lab = [r["model"].replace("-424b", "") for r in R]
    for ax, c1, c2, tt in ((a, "wave_accuracy", "arm_accuracy", "Accuracy"), (b, "wave_echo", "arm_echo", "Verbatim gold match")):
        for yy, r in zip(ys, R):
            x0, x1 = 100 * fl(r[c1]), 100 * fl(r[c2]); hot = r["model"] == "gpt-5.6-sol"; c = ACC if hot else INK
            ax.plot([x0, x1], [yy, yy], color=c if hot else LIGHT, lw=1.3 if hot else .9, zorder=1)
            ax.scatter(x0, yy, s=17, marker="o", facecolor=c, edgecolor=c, zorder=3); ax.scatter(x1, yy, s=17, marker="o", facecolor="white", edgecolor=c, linewidth=.9, zorder=3)
        ax.set_xlim(0, 100); ax.set_xlabel(tt + ", %"); ax.set_xticks([0, 25, 50, 75, 100]); ax.grid(axis="x", color="#eeeeee", lw=.4); ax.set_axisbelow(True)
    a.set_yticks(ys); a.set_yticklabels(lab, fontsize=5.8)
    g = [r for r in R if r["model"] == "gpt-5.6-sol"][0]; yy = [i for i, r in enumerate(R) if r["model"] == "gpt-5.6-sol"][0]
    a.annotate("92/100", (92, yy), xytext=(0, 5), textcoords="offset points", fontsize=5.4, color=ACC, ha="center"); a.annotate("139/300", (46.3, yy), xytext=(0, -9), textcoords="offset points", fontsize=5.4, color=ACC, ha="center")
    a.scatter([], [], s=17, facecolor=INK, edgecolor=INK, label="main wave (client for gpt-5.6-sol)"); a.scatter([], [], s=17, facecolor="white", edgecolor=INK, label="variance arm (API)")
    f.legend(loc="upper center", bbox_to_anchor=(.5, -.07), ncol=2, handletextpad=.1, columnspacing=.8, fontsize=5.6)
    panel_tag(a, "a"); panel_tag(b, "b")
    VAL["C"] = {r["model"]: [round(100 * fl(r["wave_accuracy"]), 1), round(100 * fl(r["arm_accuracy"]), 1), round(100 * fl(r["wave_echo"]), 1), round(100 * fl(r["arm_echo"]), 1)] for r in R}
    save(f, "figC.png")

# ---------------------------------------------------------------- Fig D
def parse_line(fn, pat):
    for l in open(os.path.join(OUT, fn), encoding="utf-8"):
        m = re.search(pat, l)
        if m: return m
    raise SystemExit("no line " + pat + " in " + fn)
def fig_D():
    F = rd("01_formula_out_of_sample.csv")
    def g(sch, sub, who):
        r = [x for x in F if x["scheme"] == sch and x["subsample"] == sub and x["metric"] == "ppv" and x["predictor"] == who][0]
        return fl(r["diff_formula_minus"]), fl(r["d_lo_QM"]), fl(r["d_hi_QM"])
    rows = []
    for lab, sch, sub in (("LOLO", "LOLO", "all"), ("LOMO", "LOMO", "all"), ("LOLO, questions split", "strict, LOLO", "all"), ("Jul+Aug → Oct", "WS: july+august -> october", "all"),
                          ("Mid tier → flagships", "WS: july -> flagships (tier transfer)", "all"), ("LOLO, flagships, no search arm", "LOLO", "flagships without arms with possible search")):
        rows.append((lab, "Fit schemes", g(sch, sub, "best"), g(sch, sub, "indep")))
    H = {r["set"]: r for r in rd("01_heldout_sets.csv")}
    for lab, k in (("ERNIE, Muse (Aug)", "ERNIE and Muse, august"), ("7 local models (Jul)", "7 local, july"), ("Same laboratory (Oct)", "one lab, october"), ("Product facts", "product facts")):
        r = H[k]; rows.append((lab, "Held out", (fl(r["d_bst"]), fl(r["d_bst_lo"]), fl(r["d_bst_hi"])), (fl(r["d_ind"]), fl(r["d_ind_lo"]), fl(r["d_ind_hi"]))))
    def ci(fn, pat):
        m = parse_line(fn, pat); return [float(m.group(i)) for i in range(1, 7)]
    h = ci("14_helm_natural_qa.txt", r"diff\. vs indep\. ([+-][\d.]+) \[([+-][\d.]+);([+-][\d.]+)\] \| diff\. vs best ([+-][\d.]+) \[([+-][\d.]+);([+-][\d.]+)\]")
    lb = ci("15_livebench.txt", r"vs indep\. ([+-][\d.]+) \[([+-][\d.]+);([+-][\d.]+)\] \| vs best ([+-][\d.]+) \[([+-][\d.]+);([+-][\d.]+)\]")
    km = ci("17_kim_table7.txt", r"vs indep\. ([+-][\d.]+) \[([+-][\d.]+);([+-][\d.]+)\] \| vs best ([+-][\d.]+) \[([+-][\d.]+);([+-][\d.]+)\]")
    for lab, v in (("HELM, NaturalQuestions", h), ("LiveBench, four tasks", lb), ("MMLU (Kim et al.)", km)):
        rows.append((lab, "Public data", (v[3], v[4], v[5]), (v[0], v[1], v[2])))
    z = [r for r in rd("15_livebench.csv") if r["task"] == "zebra_puzzle"][0]
    rows.append(("LiveBench zebra (no interval)", "Public data", (fl(z["formula"]) - fl(z["best"]), None, None), (fl(z["formula"]) - fl(z["independent"]), None, None)))
    f, axs = plt.subplots(1, 2, figsize=(W1, 2.85), sharey=True, gridspec_kw={"wspace": .06})
    ys = []; y = 0; last = None
    for r in rows:
        if last is not None and r[1] != last: y += .7
        ys.append(y); y += 1; last = r[1]
    for k, (ax, ttl) in enumerate(zip(axs, ("vs best single model", "vs independent errors"))):
        for r, yy in zip(rows, ys):
            v, lo, hi = r[2 + k]
            fail = (k == 0 and v > 0)
            if lo is not None:
                cross = lo <= 0 <= hi
                ax.plot([lo, hi], [yy, yy], color=ACC, lw=.9, zorder=2)
                ax.scatter(v, yy, s=16, marker="o", facecolor="white" if cross else ACC, edgecolor=ACC, linewidth=.9, zorder=3)
            else:
                ax.scatter(v, yy, s=18, marker="x", color=INK, linewidth=.9, zorder=3)
        ax.axvline(0, color=INK, lw=.6, zorder=0); ax.set_title(ttl, fontsize=6.2, pad=3, fontweight="normal"); ax.grid(axis="x", color="#eeeeee", lw=.4); ax.set_axisbelow(True)
    axs[0].set_xlim(-.18, .17); axs[1].set_xlim(-.05, .06)
    axs[0].set_yticks(ys); axs[0].set_yticklabels([r[0] for r in rows], fontsize=5.6); axs[0].invert_yaxis()
    f.subplots_adjust(bottom=.17); f.text(.5, .105, "Model minus baseline, mean absolute error of precision\n(left of zero favours the model)", fontsize=5.6, ha="center", va="top")
    axs[1].scatter([], [], s=16, facecolor=ACC, edgecolor=ACC, label="95% interval excludes 0"); axs[1].scatter([], [], s=16, facecolor="white", edgecolor=ACC, label="interval includes 0"); axs[1].scatter([], [], s=18, marker="x", color=INK, label="point only")
    h_, l_ = axs[1].get_legend_handles_labels(); f.legend(h_, l_, loc="lower center", bbox_to_anchor=(.5, -.02), ncol=3, fontsize=5.0, handletextpad=.1, columnspacing=.6)
    axs[0].annotate("+13 points high", (rows[9][2][0], ys[9]), xytext=(-2, 7), textcoords="offset points", fontsize=5.2, color=MID, ha="right") if False else None
    VAL["D"] = [[r[0]] + [None if u is None else round(u, 4) for u in (list(r[2]) + list(r[3]))] for r in rows]
    save(f, "figD.png")

# ---------------------------------------------------------------- Fig E
def fig_E():
    R = rd("14_helm_curve.csv")
    f, a = plt.subplots(figsize=(W1, 2.2))
    mid = [(fl(r["g_lo"]) + min(fl(r["g_hi"]), 1)) / 2 for r in R]
    mid = [m if m < .95 else .85 for m in mid]
    a.plot([0, 1], [0, 1], color=LIGHT, lw=.6, ls="--", zorder=0)
    xs = np.array(mid[:7]); fo = np.array([fl(r["formula"]) for r in R[:7]])
    a.plot(xs, fo, color=INK, lw=.9, ls="-", zorder=1, label="model at bin middle")
    for old, lab, mk, fc, c in ((True, "models of 2023 to early 2024", "o", "white", MID), (False, "models of 2024 to 2025", "o", ACC, ACC)):
        k = "old" if old else "new"; x = [m for m, r in zip(mid, R) if fl(r[k + "_pairs"]) > 0]; y = [fl(r[k + "_ppv"]) for r in R if fl(r[k + "_pairs"]) > 0]; s = [3 + .06 * fl(r[k + "_pairs"]) for r in R if fl(r[k + "_pairs"]) > 0]
        a.scatter(x, y, s=[min(60, max(8, 8 * np.sqrt(fl(r[k + "_pairs"])))) for r in R if fl(r[k + "_pairs"]) > 0], marker=mk, facecolor=fc, edgecolor=c, linewidth=.9, zorder=3, label=lab)
        a.plot(x, y, color=c, lw=.6, zorder=2)
    a.annotate("old / new: 74.6 / 75.9\nmodel: 84.4", (.55, .75), xytext=(.50, .44), fontsize=5.4, arrowprops=dict(arrowstyle="-", lw=.4, color=MID), ha="center")
    a.annotate("old / new: 57.6 / 76.1", (.25, .60), xytext=(.30, .27), fontsize=5.4, arrowprops=dict(arrowstyle="-", lw=.4, color=MID), ha="center")
    a.set_xlim(0, .95); a.set_ylim(0, 1.02); a.set_xlabel("Geometric mean of the pair's accuracies, g"); a.set_ylabel("Precision of agreed answers")
    a.legend(loc="lower right", handletextpad=.2, labelspacing=.25, borderaxespad=.1)
    VAL["E"] = [[round(m, 3)] + [None if x != x else round(x, 4) for x in (fl(r["old_ppv"]), fl(r["new_ppv"]), fl(r["formula"]))] + [int(fl(r["old_pairs"])), int(fl(r["new_pairs"]))] for m, r in zip(mid, R)]
    save(f, "figE.png")

# ---------------------------------------------------------------- Fig F
def fig_F():
    R = sorted(rd("04_self_agreement_by_model.csv"), key=lambda r: fl(r["cross_minus_self_eq"]))
    f, a = plt.subplots(figsize=(W1, 2.4))
    ys = np.arange(len(R))
    for yy, r in zip(ys, R):
        s0, st, cr = 100 * fl(r["self_ppv"]), 100 * fl(r["self_thinned_ppv"]), 100 * fl(r["cross_ppv"]); neg = fl(r["cross_minus_self_eq"]) < 0
        a.plot([st, cr], [yy, yy], color=INK if neg else ACC, lw=1.4, zorder=1)
        a.plot([s0, st], [yy, yy], color=LIGHT, lw=.8, zorder=1)
        a.scatter(s0, yy, s=15, marker="o", facecolor="white", edgecolor=MID, linewidth=.9, zorder=3)
        a.scatter(st, yy, s=15, marker="s", facecolor=MID, edgecolor=MID, zorder=3)
        a.scatter(cr, yy, s=17, marker="o", facecolor=ACC, edgecolor=ACC, zorder=4)
        a.text(103, yy, f"{100*fl(r['cross_minus_self_eq']):+.1f}", fontsize=5.8, va="center", ha="left", color=INK if neg else ACC, fontweight="bold" if neg else "normal")
        a.text(116, yy, f"{100*fl(r['self_coverage']):.0f}→{100*fl(r['cross_coverage']):.0f}", fontsize=5.4, va="center", ha="left", color=MID)
    a.set_yticks(ys); a.set_yticklabels([r["model"].replace("-424b-a47b", "").replace("-preview", "") for r in R], fontsize=5.8)
    a.set_xlim(15, 100); a.set_xlabel("Precision of agreed answers, %"); a.set_ylim(-.6, len(R) - .4)
    a.text(103, len(R) - .1, "diff., pts", fontsize=5.4, color=MID, ha="left"); a.text(116, len(R) - .1, "coverage, %", fontsize=5.4, color=MID, ha="left")
    a.grid(axis="x", color="#eeeeee", lw=.4); a.set_axisbelow(True)
    a.scatter([], [], s=15, facecolor="white", edgecolor=MID, label="self-agreement"); a.scatter([], [], s=15, marker="s", facecolor=MID, edgecolor=MID, label="self-agreement thinned to the two-laboratory coverage")
    a.scatter([], [], s=17, facecolor=ACC, edgecolor=ACC, label="two laboratories")
    f.legend(loc="upper center", bbox_to_anchor=(.45, -.07), ncol=1, handletextpad=.1, fontsize=5.6, labelspacing=.2)
    VAL["F"] = {r["model"]: [round(100 * fl(r[k]), 1) for k in ("self_ppv", "self_thinned_ppv", "cross_ppv", "cross_minus_self_eq", "self_coverage", "cross_coverage")] for r in R}
    save(f, "figF.png")

if __name__ == "__main__":
    only = sys.argv[1:] or list("ABCDEF")
    for k in only: globals()["fig_" + k]()
    prev = {}
    p = os.path.join(ROOT, "results", "figs_final_values.json")
    if os.path.exists(p) and sys.argv[1:]: prev = json.load(open(p))
    prev.update(VAL); json.dump(prev, open(p, "w"), ensure_ascii=False, indent=1)
