#!/usr/bin/env python3
"""Download the third-party datasets used by scripts 13, 13b, 14, 15 and 17 into data/external/.

Nothing from these datasets is redistributed in this package. Sources:
  SimpleQA test set      https://openaipublic.blob.core.windows.net/simple-evals/simple_qa_test_set.csv
  SimpleQA Verified      https://huggingface.co/datasets/google/simpleqa-verified
  Kim et al. (2025)      https://github.com/nikhgarg/llm_correlated_errors_public  (data/helm/*.csv)
  HELM Lite              gs://crfm-helm-public/lite/benchmark_output/runs/v<version>/natural_qa:mode=closedbook,model=<model>/
  LiveBench              https://huggingface.co/datasets/livebench/{model_answer,model_judgment,math,reasoning}

Usage: python3 fetch_external_data.py [simpleqa verified kim helm livebench]   (no argument: everything, about 150 MB)
Only the Python standard library is needed. Existing files are kept."""
import os, sys, urllib.request, urllib.parse, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(ROOT, "data", "external")
META = os.path.join(ROOT, "data", "metadata")

def get(url, dest, tries=4):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=300) as r, open(dest + ".part", "wb") as f:
                n = int(r.headers.get("Content-Length") or 0); got = 0
                while True:
                    b = r.read(1 << 20)
                    if not b: break
                    f.write(b); got += len(b)
                if n and got != n: raise IOError("short read %d of %d" % (got, n))
            os.replace(dest + ".part", dest); print("ok", dest); return
        except Exception as e:
            print("retry", url, e); time.sleep(3 * (k + 1))
    raise SystemExit("failed: " + url)

def simpleqa():
    get("https://openaipublic.blob.core.windows.net/simple-evals/simple_qa_test_set.csv", os.path.join(EXT, "simpleqa", "simple_qa_test_set.csv"))

def verified():
    get("https://huggingface.co/datasets/google/simpleqa-verified/resolve/main/simpleqa_verified.csv", os.path.join(EXT, "simpleqa_verified", "simpleqa_verified.csv"))

def kim():
    for f in ("model_accuracy", "model_correlations", "model_overview"):
        get("https://raw.githubusercontent.com/nikhgarg/llm_correlated_errors_public/main/data/helm/%s.csv" % f, os.path.join(EXT, "kim", f + ".csv"))

def helm():
    """Each model is read from the HELM Lite release in which it first appears (version listed in helm_models.txt)."""
    for l in open(os.path.join(META, "helm_models.txt")):
        if not l.strip(): continue
        m, ver = l.split()
        base = "https://storage.googleapis.com/crfm-helm-public/lite/benchmark_output/runs/v%s/" % ver
        d = os.path.join(EXT, "helm", m)
        run = urllib.parse.quote("natural_qa:mode=closedbook,model=%s" % m, safe="")
        for fn in ("display_predictions.json", "instances.json", "run_spec.json"):
            get(base + run + "/" + fn, os.path.join(d, fn))
        if not os.path.exists(os.path.join(d, "version.txt")):
            open(os.path.join(d, "version.txt"), "w").write(ver)

def livebench():
    hf = "https://huggingface.co/datasets/livebench/%s/resolve/main/data/%s"
    get(hf % ("model_answer", "leaderboard-00000-of-00001.parquet"), os.path.join(EXT, "livebench", "model_answer.parquet"))
    get(hf % ("model_judgment", "leaderboard-00000-of-00001.parquet"), os.path.join(EXT, "livebench", "model_judgment.parquet"))
    get(hf % ("math", "test-00000-of-00001.parquet"), os.path.join(EXT, "livebench", "q_math.parquet"))
    get(hf % ("reasoning", "test-00000-of-00001.parquet"), os.path.join(EXT, "livebench", "q_reasoning.parquet"))

STEPS = {"simpleqa": simpleqa, "verified": verified, "kim": kim, "helm": helm, "livebench": livebench}
if __name__ == "__main__":
    for s in (sys.argv[1:] or list(STEPS)):
        print("==", s); STEPS[s]()
