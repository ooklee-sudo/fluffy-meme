"""Step 11a: platform usage data from OpenRouter's public statistics.

OpenRouter is an API marketplace through which applications (coding agents, chat front ends,
role-play sites, enterprise tools) route requests to hundreds of models. For every listed model it
publishes, on its public model pages, daily usage for the last ~30 days (requests, tokens, tool
calls) and the top applications using the model, with each application's category. We collect:

  data/raw/openrouter/models.json            model catalog (pricing, open weights, creation date)
  data/raw/openrouter/activity/<slug>.json   daily usage per model
  data/raw/openrouter/apps/<slug>.json       top apps per model (with categories)

Requests are spaced out; existing files are skipped so the script is resumable.
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "openrouter"
API = "https://openrouter.ai/api/frontend/v1/public/stats"


def get(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}), timeout=60) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(2 ** (k + 1))


def main():
    (RAW / "activity").mkdir(parents=True, exist_ok=True)
    (RAW / "apps").mkdir(parents=True, exist_ok=True)
    cat = get("https://openrouter.ai/api/v1/models")
    (RAW / "models.json").write_text(json.dumps(cat))
    slugs = sorted({m["canonical_slug"] for m in cat["data"] if m.get("canonical_slug")})
    for n, s in enumerate(slugs):
        fn = s.replace("/", "__") + ".json"
        for kind, ep in (("activity", "model-activity"), ("apps", "top-apps-for-model")):
            out = RAW / kind / fn
            if out.exists():
                continue
            q = urllib.parse.urlencode({"permaslug": s, "variant": "standard"})
            try:
                out.write_text(json.dumps(get(f"{API}/{ep}?{q}")))
            except Exception as e:  # noqa: BLE001
                print("failed", s, kind, e, flush=True)
            time.sleep(0.4)
        if n % 50 == 0:
            print(n, len(slugs), flush=True)


if __name__ == "__main__":
    main()
