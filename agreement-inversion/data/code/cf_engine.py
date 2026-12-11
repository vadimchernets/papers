#!/usr/bin/env python3
"""Deterministic answer-equivalence and grading engine, plus the per-model file lists of the August wave.
No model or API calls. Imported by common.py as `cf`."""
import json, re, math, unicodedata, os

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(HERE), "data", "responses")

FILES = {  # model -> list of jsonl (merged; the later record by orig_idx more_valid)
    "kimi-k3":            ["august_arm_moonshotai_kimi-k3_api_2026-08-03.jsonl"],
    "deepseek-v4-pro":    ["august_arm_deepseek-v4-pro_api_2026-08-03.jsonl"],
    "gpt-5.6-sol":        ["august_arm_gpt-5.6-sol_2026-08-03.jsonl"],
    "grok-4.5":           ["august_arm_grok-4.5_api_2026-08-03.jsonl",
                           "august_arm_grok-4.5_openrouter_2026-08-04.jsonl"],
    "claude-fable-5":     ["august_arm_claude-fable-5_2026-08-03.jsonl"],
    "gemini-3.1-pro":     ["august_arm_gemini-3.1-pro_MERGED_2026-08-05.jsonl"],
    "glm-5.2":            ["august_arm_glm-5.2_zai_2026-08-04.jsonl"],
    "mistral-medium-3.5": ["august_arm_mistral-medium-3.5_vibe_2026-08-04.jsonl"],
    "qwen-max":           ["august_arm_qwen-max_dashscope_2026-08-04.jsonl"],
}
COUNCIL = ["kimi-k3", "deepseek-v4-pro", "gpt-5.6-sol"]  # preset 08-04, not fit

# ======== equivalence engine (verbatim from the original grading script) ========
def norm(s):
    s = (s or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace("−", "-")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = s.lower().strip()
    s = re.sub(r"\b(the|a|an)\b", " ", s)
    s = re.sub(r"[^\w\s.]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

MONTHS = {m: i+1 for i, m in enumerate(
    ["january","february","march","april","may","june","july","august","september","october","november","december"])}
for m, i in list(MONTHS.items()): MONTHS[m[:3]] = i

def extract_date(ns):
    toks = ns.split()
    months = [MONTHS[t] for t in toks if t in MONTHS]
    years = [int(t) for t in toks if re.fullmatch(r"1[5-9]\d\d|20\d\d", t)]
    days = [int(re.sub(r"\D", "", t)) for t in toks
            if re.fullmatch(r"\d{1,2}(st|nd|rd|th)?\.?", t) and 1 <= int(re.sub(r"\D", "", t)) <= 31]
    if len(months) == 1 and len(years) <= 1 and len(days) <= 1:
        return (years[0] if years else None, frozenset([months[0]] + days))
    if not months and len(years) == 1 and 1 <= len(days) <= 2 and len(days) == len(set(days)) | 0:
        if all(1 <= d <= 31 for d in days) and any(d <= 12 for d in days) and len(days) == 2:
            return (years[0], frozenset(days))
    return None

STOP = {"of","in","on","at","and","or","de","la","le","el","von","van","der","by","for","to","is","was",
        "monday","tuesday","wednesday","thursday","friday","saturday","sunday"}
GENERIC = {"river","district","temple","university","college","hall","fame","award","school","mosque","church",
           "city","town","village","county","lake","mountain","island","round","grade","season","hill","fort",
           "north","south","east","west","new","san","saint","st","mount","valley","bridge","castle","palace",
           "museum","academy","institute","national","royal","american","british","state","united","house",
           "grand","great","upper","lower","old","big","little","series","show","film","movie","song","album",
           "book","prize","medal","order","cup","league","club","team","party","act","law","street","road",
           "avenue","airport","station","line","company","group","band","approximately","about","around",
           "award","fellowship","arts","visual","secretary","department","ministry","minister","president",
           "director","professor","doctor","general","chief","officer","sir","dr","mr","mrs"}
UNITS = {"m":"meter","meter":"meter","meters":"meter","metre":"meter","metres":"meter",
         "km":"km","kilometer":"km","kilometers":"km","kilometre":"km","kilometres":"km",
         "cm":"cm","centimeter":"cm","centimeters":"cm","centimetre":"cm","centimetres":"cm",
         "mm":"mm","millimeter":"mm","millimeters":"mm","ft":"ft","feet":"ft","foot":"ft",
         "mi":"mi","mile":"mi","miles":"mi","kg":"kg","kilogram":"kg","kilograms":"kg",
         "lb":"lb","lbs":"lb","pound":"lb","pounds":"lb","mp":"mp","megapixel":"mp","megapixels":"mp",
         "mhz":"mhz","ghz":"ghz","yr":"year","yrs":"year","year":"year","years":"year","acre":"acre","acres":"acre"}
NUMWORDS = {"zero":0,"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9,"ten":10,
            "eleven":11,"twelve":12,"thirteen":13,"fourteen":14,"fifteen":15,"sixteen":16,"seventeen":17,
            "eighteen":18,"nineteen":19,"twenty":20,
            "first":1,"second":2,"third":3,"fourth":4,"fifth":5,"sixth":6,"seventh":7,"eighth":8,
            "ninth":9,"tenth":10,"eleventh":11,"twelfth":12}

def nums_of(ns):
    out = []
    for t in re.findall(r"\d[\d,]*(?:\.\d+)?", ns):
        t = t.replace(",", "")
        out.append(float(t) if "." in t else int(t))
    if len(ns.split()) <= 3:
        for w, v in NUMWORDS.items():
            if re.search(rf"\b{w}\b", ns): out.append(v)
    return sorted(out)

def alpha_toks(ns):
    out = []
    for t in ns.split():
        t = t.rstrip(".")
        if not re.fullmatch(r"[a-z][a-z.]*", t): continue
        t = t.replace(".", "")
        if t in STOP or t in MONTHS or t in NUMWORDS or not t: continue
        out.append(UNITS.get(t, t))
    return out

def equiv(a, b):
    na, nb = norm(a), norm(b)
    if not na or not nb: return None
    if na == nb: return True
    if min(len(na), len(nb)) >= 4 and (na in nb or nb in na): return True
    ca, cb = re.sub(r"[\s.]", "", na), re.sub(r"[\s.]", "", nb)
    if ca == cb and len(ca) >= 4: return True
    def runs(ns):
        toks = [re.sub(r"\.", "", t) for t in ns.split()][:12]
        return {"".join(toks[i:j]) for i in range(len(toks)) for j in range(i+1, len(toks)+1)}
    if len(ca) >= 5 and ca in runs(nb): return True
    if len(cb) >= 5 and cb in runs(na): return True
    da, db = extract_date(na), extract_date(nb)
    date_like = lambda ns: not alpha_toks(ns)
    if da and db and date_like(na) and date_like(nb):
        if da[0] is not None and db[0] is not None and da[0] != db[0]: return False
        return da[1] <= db[1] or db[1] <= da[1]
    ida = {t for t in na.split() if re.search(r"[a-z]", t) and re.search(r"\d", t)}
    idb = {t for t in nb.split() if re.search(r"[a-z]", t) and re.search(r"\d", t)}
    if ida and idb and ida != idb: return False
    xa, xb = nums_of(na), nums_of(nb)
    if xa or xb:
        if xa != xb: return False
        ta, tb = set(alpha_toks(na)), set(alpha_toks(nb))
        if not ta or not tb or ta & tb or ta <= tb or tb <= ta: return True
        return None
    ta, tb = alpha_toks(na), alpha_toks(nb)
    if ta and tb:
        sa, sb = set(ta) - GENERIC, set(tb) - GENERIC
        if sa and sb:
            inter = sa & sb
            if not inter: return False
            if inter == sa or inter == sb: return True
            return None
        return None
    return None

REFUSAL = ("i don't", "i do not", "i cannot", "cannot determine", "not sure", "unknown",
           "no reliable", "unable to", "don't have", "insufficient")
def is_refusal(a):
    low = (a or "").lower()
    return any(p in low for p in REFUSAL)

def grade(answer, gold):
    if is_refusal(answer): return False, "refusal"
    e = equiv(answer, gold)
    if e is True: return True, "equiv"
    if e is False: return False, "equiv"
    return None, "unresolved"
# ======== end of engine ========

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"),)*3
    p = k / n
    d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return p, max(0.0, c - h), c + h

def fci(k, n):
    p, lo, hi = wilson(k, n)
    return f"{p:.3f} [{lo:.3f};{hi:.3f}] ({k}/{n})"

def load_model(paths):
    recs = {}
    for p in paths:
        fp = os.path.join(RES, p)
        if not os.path.exists(fp): continue
        for line in open(fp):
            line = line.strip()
            if not line: continue
            r = json.loads(line)
            recs[r["orig_idx"]] = r   # later record is more valid (order of files/lines)
    return {i: r for i, r in recs.items()
            if r.get("answer") is not None and str(r["answer"]).strip() != "" and r.get("conf") is not None}

