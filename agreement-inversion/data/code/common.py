#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shared loader and counting engine for flagship computations. Reads source files only; no model calls.

Grader and equivalence: the frozen engine in cf_engine.py.
The fitted constants are read from data/metadata/certification_model_params.json and never rewritten here.
Wave loading repeats it line by line (mk, lf, cells), equality check of the 335 cells and constants in 01_formula_oos.py.
"""
import sys, os, json, math, itertools, hashlib, csv
from collections import defaultdict
from functools import lru_cache

sys.dont_write_bytecode = True
import numpy as np
from scipy import sparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # package root
DATA = os.path.join(ROOT, "data")
RES = os.path.join(DATA, "responses")             # our collected model responses (jsonl)
META = os.path.join(DATA, "metadata")
EXT = os.path.join(DATA, "external")              # third-party data, filled by fetch_external_data.py
TAB = os.path.join(ROOT, "results", "tables"); FIG = os.path.join(ROOT, "results", "figures"); OUT = os.path.join(ROOT, "results", "logs")
for d in (TAB, FIG, OUT): os.makedirs(d, exist_ok=True)
sys.path.insert(0, HERE)
import cf_engine as cf  # noqa
ENGINE_SHA = hashlib.sha256(open(os.path.join(HERE, "cf_engine.py"), "rb").read()).hexdigest()
PARAMS = json.load(open(os.path.join(META, "certification_model_params.json")))
SEED = 20261107

equiv = lru_cache(maxsize=None)(cf.equiv)
grade_cached = lru_cache(maxsize=None)(cf.grade)

# ------------------------------------------------------------------ reading
def jl(path):
    for l in open(path):
        l = l.strip()
        if l: yield json.loads(l)

def load_simpleqa():
    """Public SimpleQA test set (downloaded by fetch_external_data.py): row index -> dict(problem, answer)."""
    p = os.path.join(EXT, "simpleqa", "simple_qa_test_set.csv")
    if not os.path.exists(p): raise SystemExit("missing " + p + ": run fetch_external_data.py first")
    return {i: r for i, r in enumerate(csv.DictReader(open(p, encoding="utf-8")))}

def load_q106():
    """The 106 hard questions: orig_idx -> dict(question, gold), text taken from the public SimpleQA test set."""
    S = load_simpleqa()
    return {i: {"orig_idx": i, "question": S[i]["problem"], "gold": S[i]["answer"]} for i in json.load(open(os.path.join(META, "hard106_idx.json")))["orig_idx"]}

def loadj(fn):
    return {(g["orig_idx"], g["provider"]): g for g in jl(os.path.join(RES, fn))}

def mk(recs, july=False, grader=None):
    """as the original fitting code (mk) + confidence. Value: (answer, correct True/False/None, refusal, conf)."""
    g = grader or (lambda a, gold: grade_cached(a, gold)[0])
    out = {}
    for i, r in recs.items():
        a = r.get("answer")
        if a in (None, ""): continue
        c = r.get("conf"); c = -1 if c is None else c
        if (july and r.get("method") == "refusal") or cf.is_refusal(a): out[i] = (a, False, True, c)
        else: out[i] = (a, g(a, r["gold"]), False, c)
    return out

def lf(prefix):
    d = {}
    for fn in sorted(os.listdir(RES)):
        if fn.startswith(prefix) and fn.endswith(".jsonl"):
            for r in jl(os.path.join(RES, fn)): d[r["orig_idx"]] = r
    return d

JULY_NAME = {"anthropic": "claude-haiku-4-5", "openai": "gpt-5-mini", "google": "gemini-3.6-flash", "xai": "grok-4-fast",
             "deepseek": "deepseek-chat", "alibaba": "qwen-plus", "moonshot": "kimi-k3", "zhipu": "glm-4.5", "mistral": "mistral-small"}
LABS_AUG = {"kimi-k3": "moonshot", "deepseek-v4-pro": "deepseek", "gpt-5.6-sol": "openai", "grok-4.5": "xai", "claude-fable-5": "anthropic",
            "gemini-3.1-pro": "google", "glm-5.2": "zhipu", "mistral-medium-3.5": "mistral", "qwen-max": "alibaba"}
LABS_OCT = {"gpt-6.1-sol": "openai", "claude-opus-5-5": "anthropic", "claude-fable-5-1": "anthropic", "gpt-6-astra": "openai",
            "gpt-6-sol": "openai", "kimi-k3": "moonshot", "gemini-3.8-flash": "google"}
LABS_AF = {"gpt-5.6-sol": "openai", "claude-fable-5": "anthropic", "deepseek-v4-pro": "deepseek", "moonshotai_kimi-k3": "moonshot"}
LOCAL_LAB = {"gemma4:e4b": "google", "llama3.2:3b": "meta", "phi4-mini": "microsoft", "qwen3:8b": "alibaba", "deepseek-r1:8b": "deepseek",
             "glm4:9b": "zhipu", "mistral": "mistral"}
PROD_NAME = {"anthropic": "claude-opus(cli)", "openai": "gpt-5.4(codex)", "xai": "grok(cli)", "qwen": "qwen-plus", "mistral": "mistral-small", "zhipu": "glm-4.5"}
PROD_LAB = {"anthropic": "anthropic", "openai": "openai", "xai": "xai", "qwen": "alibaba", "mistral": "mistral", "zhipu": "zhipu"}
FILES11_EXTRA = {"ernie-4.5-vl-424b": (["august_arm_ernie-4.5-vl-424b_smoke_2026-08-05.jsonl", "august_arm_ernie-4.5-vl-424b_hf_2026-08-05.jsonl",
                                        "august_arm_ernie-4.5-vl-424b_2026-08-05.jsonl"], "baidu"),
                 "muse-spark-1.1": (["august_arm_muse-spark-1.1_2026-08-05.jsonl"], "meta")}
GEMINI11 = ["august_arm_gemini-3.1-pro_lowreason_2026-08-05.jsonl", "august_arm_gemini-3.1-pro_MERGED_2026-08-05.jsonl"]

# Arms where web search is not excluded: the client did not disable tools (see the access-mode table of the paper).
def suspect(wave, model):
    if model.startswith("gpt-6"): return True
    if wave in ("aug-flag", "aug-flag11") and model == "gpt-5.6-sol": return True
    if wave.startswith("oct-") and model in ("kimi-k3", "gemini-3.8-flash"): return True
    if wave == "product" and model in ("gpt-5.4(codex)", "grok(cli)"): return True
    return False

def load_all(grader=None):
    """returns T: wave -> model -> (lab, answers). Composition of waves aug-flag, oct-*, aug-fresh, july-mid exactly as in the fit."""
    T = {}
    JFR = loadj("frontier_graded.jsonl"); JLO = loadj("local_simpleqa_graded.jsonl")
    mid = defaultdict(dict)
    for (i, p), g in JFR.items(): mid[p][i] = g
    T["july-mid"] = {JULY_NAME[p]: (p, mk(d, True, grader)) for p, d in mid.items()}
    T["aug-flag"] = {m: (LABS_AUG[m], mk(cf.load_model(fs), False, grader)) for m, fs in cf.FILES.items()}
    for s in ("fresh", "hard106", "strat"):
        T["oct-" + s] = {}
        for m in LABS_OCT:
            d = lf(f"refresh_2026-10_{s}_{m}")
            if d: T["oct-" + s][m] = (LABS_OCT[m], mk(d, False, grader))
    T["aug-fresh"] = {m.replace("moonshotai_", ""): (l, mk(lf(f"fresh_set_{m}_"), False, grader)) for m, l in LABS_AF.items()}
    # outside the fit
    lo = defaultdict(dict)
    for (i, p), g in JLO.items(): lo[p][i] = g
    T["july-local"] = {p: (LOCAL_LAB[p], mk(d, True, grader)) for p, d in lo.items()}
    T["aug-flag11"] = {m: v for m, v in T["aug-flag"].items()}
    T["aug-flag11"]["gemini-3.1-pro"] = ("google", mk(cf.load_model(GEMINI11), False, grader))
    for m, (fs, l) in FILES11_EXTRA.items(): T["aug-flag11"][m] = (l, mk(cf.load_model(fs), False, grader))
    pr = defaultdict(dict)
    for fn in sorted(os.listdir(RES)):
        if fn.startswith("product_") and fn.endswith(".jsonl"):
            for r in jl(os.path.join(RES, fn)): pr[r["provider"]][r["orig_idx"]] = r
    T["product"] = {PROD_NAME[p]: (PROD_LAB[p], mk(d, False, grader)) for p, d in pr.items()}
    return T

def difficulty():
    """Quintiles over 16 july models (as in the July analysis and in the fit) and the list h106."""
    JFR = loadj("frontier_graded.jsonl"); JLO = loadj("local_simpleqa_graded.jsonl")
    qn, qd = defaultdict(int), defaultdict(int)
    for (i, p), g in list(JFR.items()) + list(JLO.items()):
        qn[i] += 1 if g["correct"] else 0; qd[i] += 1
    qs = sorted(qd, key=lambda i: (qn[i] / qd[i], i))
    Q = {i: min(4, r * 5 // len(qs)) for r, i in enumerate(qs)}
    H = set(json.load(open(os.path.join(META, "hard106_idx.json")))["orig_idx"])
    assert len(H) == 106
    return Q, H

QUINT, HARD = difficulty()
def band(i):
    if i in HARD: return "h106"
    return {0: "Q1", 1: "Q23", 2: "Q23", 3: "Q45", 4: "Q45"}[QUINT[i]]

def ns_of(wave):
    return "fr" if "fresh" in wave else ("pr" if wave == "product" else "sq")

# ------------------------------------------------------------------ question index
class QIndex:
    def __init__(self): self.ix = {}; self.keys = []
    def get(self, ns, i):
        k = (ns, i)
        if k not in self.ix: self.ix[k] = len(self.keys); self.keys.append(k)
        return self.ix[k]

# ------------------------------------------------------------------ counting engine: cell x question -> sparse counters
KEYS = ["n", "c1", "c2", "bc", "bw", "obc", "obw", "omix",          # both solved (fit definitions)
        "nall", "open", "rres", "rok", "rres_o", "rok_o", "rerr", "rerr_c", "fl_any", "fl80",  # released answer (definitions as in the pre-declared analysis)
        "conf", "cf", "conf_o", "cf_o"]

def open_gate(x1, r1, x2, r2):
    return (not r1) and (not r2) and equiv(x1, x2) is True

class Engine:
    """Rows = cells (wave, band, pair), columns = questions. counts(w) computes all counters under question weights."""
    def __init__(self):
        self.q = QIndex(); self.cells = []; self._rows = {k: [] for k in KEYS}
    def add(self, wave, bandname, m1, l1, d1, m2, l2, d2, ids, released=None, min_n=0):
        """ids: candidates; released: name of the released model, None = the more accurate member on this cell."""
        ii = [i for i in ids if i in d1 and i in d2]
        if released is None:
            def acc(d):
                r = [d[i][1] for i in ii if d[i][1] is not None]
                return (sum(r) / len(r)) if r else -1
            released = m1 if acc(d1) >= acc(d2) else m2
        A, B = (d1, d2) if released == m1 else (d2, d1)
        row = len(self.cells); nres = 0
        ns = ns_of(wave)
        for i in ii:
            q = self.q.get(ns, i)
            x1, k1, r1, f1 = d1[i]; x2, k2, r2, f2 = d2[i]
            op = open_gate(x1, r1, x2, r2)
            def put(k, v=1):
                if v: self._rows[k].append((row, q, float(v)))
            if k1 is not None and k2 is not None:
                nres += 1
                put("n"); put("c1", k1); put("c2", k2)
                if k1 and k2: put("bc"); put("obc", op)
                if (not k1) and (not k2): put("bw"); put("obw", op)
                if op and (k1 != k2): put("omix")
            put("nall"); put("open", op)
            xa, ka, ra, fa = A[i]; xb, kb, rb, fb = B[i]
            if ka is not None:
                put("rres"); put("rok", ka)
                if op: put("rres_o"); put("rok_o", ka)
                if ka is False:
                    put("rerr")
                    if not op: put("rerr_c")
                if fa >= 80:
                    put("conf"); put("cf", not ka)
                    if op: put("conf_o"); put("cf_o", not ka)
            if op and ka is False and kb is False:
                put("fl_any")
                if fa >= 80 and fb >= 80: put("fl80")
        if nres < min_n:   # roll back the rows of this cell
            for k in KEYS:
                while self._rows[k] and self._rows[k][-1][0] == row: self._rows[k].pop()
            return None
        self.cells.append(dict(src=wave, band=bandname, m1=m1, m2=m2, l1=l1, l2=l2, released=released, row=row,
                               sus1=suspect(wave, m1), sus2=suspect(wave, m2)))
        return row
    def freeze(self):
        nr, nq = len(self.cells), len(self.q.keys)
        self.M = {}
        for k in KEYS:
            if self._rows[k]:
                r, q, v = zip(*self._rows[k])
            else:
                r, q, v = (), (), ()
            self.M[k] = sparse.csr_matrix((v, (r, q)), shape=(nr, nq))
        self.nq = nq
        self.m1 = [c["m1"] for c in self.cells]; self.m2 = [c["m2"] for c in self.cells]
        self.ns = np.array([k[0] for k in self.q.keys])
        self.qid = [k[1] for k in self.q.keys]
        del self._rows
        return self
    def counts(self, w=None):
        w = np.ones(self.nq) if w is None else w
        return {k: self.M[k].dot(w) for k in KEYS}

def boot_q(eng, rng):
    """Question weights: multinomial resample within each question set (SimpleQA, fresh, product)."""
    w = np.zeros(eng.nq)
    for ns in np.unique(eng.ns):
        idx = np.where(eng.ns == ns)[0]
        w[idx] = rng.multinomial(len(idx), np.ones(len(idx)) / len(idx))
    return w

MODEL_GROUPS = [
    ["claude-haiku-4-5", "gpt-5-mini", "gemini-3.6-flash", "grok-4-fast", "deepseek-chat", "qwen-plus", "glm-4.5", "mistral-small"],
    ["kimi-k3", "deepseek-v4-pro", "gpt-5.6-sol", "grok-4.5", "claude-fable-5", "gemini-3.1-pro", "glm-5.2", "mistral-medium-3.5", "qwen-max", "ernie-4.5-vl-424b", "muse-spark-1.1"],
    ["gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "claude-opus-5-5", "claude-fable-5-1", "gemini-3.8-flash"],
]
def boot_m(rng, groups=MODEL_GROUPS):
    """Model weights: resample within group (july, august, october); kimi-k3 one cluster across all waves."""
    w = defaultdict(lambda: 1.0)
    for g in groups:
        c = rng.multinomial(len(g), np.ones(len(g)) / len(g))
        for m, v in zip(g, c): w[m] = float(v)
    return w

# ------------------------------------------------------------------ summaries
def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"), float("nan"), float("nan"))
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (p, max(0.0, c - h), min(1.0, c + h))

def mcnemar_p(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)

def pct(a, lo=2.5, hi=97.5):
    a = np.asarray(a, float); a = a[~np.isnan(a)]
    if len(a) == 0: return (float("nan"), float("nan"))
    return (float(np.percentile(a, lo)), float(np.percentile(a, hi)))

def write_csv(name, rows, fields=None):
    if not rows: return
    fields = fields or list(rows[0].keys())
    p = os.path.join(TAB, name)
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
    return p

class Log:
    def __init__(self, name): self.p = os.path.join(OUT, name); self.f = open(self.p, "w")
    def __call__(self, *a):
        s = " ".join(str(x) for x in a); print(s); self.f.write(s + "\n"); self.f.flush()

def fmtp(k, n):
    p, lo, hi = wilson(k, n)
    return f"{k}/{n} = {100*p:.1f}% [{100*lo:.1f}; {100*hi:.1f}]" if n else f"{k}/{n}"

# ------------------------------------------------------------------ formula
lgs = lambda x: 1 / (1 + np.exp(-x))
RHO_COARSE = np.arange(0, 4.0, 0.1)

def fit_logit(x, y, n, w=None, start=(-2.78, 3.08)):
    """MLE of the logistic on aggregated counts (newton); equivalent to the fit grid with step 0.02, but faster."""
    b = np.array(start, float); X = np.c_[np.ones_like(x), x]
    for _ in range(30):
        p = lgs(X.dot(b)); p = np.clip(p, 1e-9, 1 - 1e-9)
        g = X.T.dot(y - n * p); W = n * p * (1 - p)
        H = (X.T * W).dot(X) + 1e-9 * np.eye(2)
        d = np.linalg.solve(H, g); b = b + d
        if np.abs(d).max() < 1e-6: break
    return b

def _rho_ll(r, a1, a2, g2, bw, n):
    # r: array; returns the log-likelihood for each r
    base = (1 - a1) * (1 - a2); cap = 1 - np.maximum(a1, a2)
    P = np.minimum(np.exp(np.outer(r, g2)) * base, cap)
    P = np.clip(P, 1e-9, 1 - 1e-9)
    return (bw * np.log(P) + (n - bw) * np.log(1 - P)).sum(axis=1)

def fit_rho(a1, a2, bw, n):
    g2 = a1 * a2
    ll = _rho_ll(RHO_COARSE, a1, a2, g2, bw, n); c = RHO_COARSE[int(np.argmax(ll))]
    fine = np.arange(max(0, c - 0.1), c + 0.1001, 0.02)
    ll = _rho_ll(fine, a1, a2, g2, bw, n)
    return float(fine[int(np.argmax(ll))])

def fit_rho_exact(a1, a2, bw, n):
    grid = np.array([x / 100 for x in range(0, 400, 2)])
    ll = _rho_ll(grid, a1, a2, a1 * a2, bw, n)
    return float(grid[int(np.argmax(ll))])

def fit_kappa_exact(g, y, n):
    best = None
    k0s = np.array([x / 100 for x in range(-500, 0, 2)]); k1s = np.array([x / 100 for x in range(0, 600, 2)])
    for k0 in k0s:
        K = lgs(k0 + np.outer(k1s, g))
        K = np.clip(K, 1e-300, 1 - 1e-16)
        ll = (y * np.log(K) + (n - y) * np.log(1 - K)).sum(axis=1)
        j = int(np.argmax(ll))
        if best is None or ll[j] > best[0]: best = (ll[j], k0, k1s[j])
    return float(best[1]), float(best[2])

def fit(C, a1, a2, mask, is_h, cw=None):
    """Fit of all constants on cells mask. C: counters; cw: cell weights (model resample)."""
    cw = np.ones(len(a1)) if cw is None else cw
    use = mask & (C["n"] > 0) & (cw > 0)
    g = np.sqrt(np.clip(a1 * a2, 0, 1))
    nh = use & (~is_h) & (C["bw"] > 0)
    y = C["obw"][nh] * cw[nh]; n = C["bw"][nh] * cw[nh]
    k0, k1 = fit_logit(g[nh], y, n)
    r1 = fit_rho(a1[use], a2[use], (C["bw"][use] * cw[use]), (C["n"][use] * cw[use]))
    bc = (C["bc"][use] * cw[use]).sum(); obc = (C["obc"][use] * cw[use]).sum()
    eta = obc / bc if bc > 0 else 0.989
    hh = use & is_h
    eh = (lgs(k0 + k1 * g[hh]) * C["bw"][hh] * cw[hh]).sum()
    mh = (C["obw"][hh] * cw[hh]).sum() / eh if eh > 0 else 1.0
    kc = y.sum() / n.sum() if n.sum() > 0 else 0.11
    den = kc * (C["bw"][hh] * cw[hh]).sum()
    mhc = (C["obw"][hh] * cw[hh]).sum() / den if den > 0 else 1.0
    # logistic PPV from logit(g) as a black box with the same number of parameters (baseline for reference)
    op = use & ((C["obc"] + C["obw"]) > 0)
    xg = np.log(np.clip(g[op], 1e-3, 1 - 1e-3) / (1 - np.clip(g[op], 1e-3, 1 - 1e-3)))
    bl = fit_logit(xg, C["obc"][op] * cw[op], (C["obc"][op] + C["obw"][op]) * cw[op], start=(0.0, 1.0)) if op.sum() >= 2 else np.array([0.0, 1.0])
    return dict(k0=k0, k1=k1, r1=r1, eta=eta, mh=mh, kc=kc, mhc=mhc, bl=bl)

def predict(P, a1, a2, is_h, mode="model"):
    g = np.sqrt(np.clip(a1 * a2, 0, 1))
    if mode == "constant":
        k = np.minimum(1.0, P["kc"] * np.where(is_h, P["mhc"], 1.0)); r = P["r1"]
    elif mode == "kappa0":
        k = np.zeros_like(g); r = 0.0
    else:
        k = np.minimum(1.0, lgs(P["k0"] + P["k1"] * g) * np.where(is_h, P["mh"], 1.0)); r = 0.0 if mode == "indep" else P["r1"]
    W = np.minimum(np.exp(r * g * g) * (1 - a1) * (1 - a2), 1 - np.maximum(a1, a2))
    Cc = np.maximum(a1 + a2 - 1 + W, 0)
    oc = P["eta"] * Cc; ow = k * W; cov = oc + ow
    with np.errstate(invalid="ignore", divide="ignore"):
        ppv = np.where(cov > 0, oc / cov, np.nan)
    return dict(ppv=ppv, cov=cov, floor=ow, oc=oc, ow=ow, W=W, kappa=k)

def predict_logitg(P, a1, a2):
    g = np.clip(np.sqrt(np.clip(a1 * a2, 0, 1)), 1e-3, 1 - 1e-3)
    return lgs(P["bl"][0] + P["bl"][1] * np.log(g / (1 - g)))

FROZEN = dict(k0=PARAMS["kappa_k0"], k1=PARAMS["kappa_k1"], r1=PARAMS["rho_r1"], eta=PARAMS["eta"], mh=PARAMS["h106_multiplier"],
              kc=PARAMS["baseline_constant_kappa"]["kappa"], mhc=PARAMS["baseline_constant_kappa"]["h106_multiplier"], bl=np.array([0.0, 1.0]))

def regime(ppv, drel, flagged):
    if ppv != ppv: return "na"
    if ppv < 0.5: return "I"
    if drel <= 0.02: return "II"
    if flagged >= 0.5: return "III"
    return "partial"

def build_cells_frozen(T, eng=None):
    """The same cells as in the fit (335 pcs): different labs, n >= 15 solved by both."""
    eng = eng or Engine()
    for t in ("july-mid", "aug-flag", "oct-fresh", "oct-hard106", "oct-strat", "aug-fresh"):
        M = T[t]
        allids = sorted(set().union(*[set(d) for _, (l, d) in M.items()]))
        groups = {"fresh": allids} if "fresh" in t else {b: [i for i in allids if band(i) == b] for b in ("Q1", "Q23", "Q45", "h106")}
        for b, ids in groups.items():
            for (m1, (l1, d1)), (m2, (l2, d2)) in itertools.combinations(sorted(M.items()), 2):
                if l1 == l2: continue
                eng.add(t, b, m1, l1, d1, m2, l2, d2, ids, min_n=15)
    return eng
