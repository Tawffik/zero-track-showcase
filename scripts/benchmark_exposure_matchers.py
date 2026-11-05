#!/usr/bin/env python3
"""Offline benchmark for exposure matchers — no network."""
from __future__ import annotations
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from zero_track.classify_body import classify_fixed_path_body

TRUE_POS = [
    ("/.git/HEAD", "ref: refs/heads/main\n"),
    ("/.git/config", "[core]\n\trepositoryformatversion = 0\n"),
    ("/.env", "DATABASE_URL=postgres://u:s@db/app\nAPI_KEY=sk_live_abc123xyz\n"),
    ("/actuator/env", '{"propertySources":[{"name":"systemEnvironment"}]}'),
    ("/app.js.map", '{"version":3,"sources":["a.ts"],"mappings":"AAAA"}'),
    ("/openapi.json", '{"openapi":"3.0.0","info":{"title":"x"},"paths":{}}'),
]
TRUE_NEG = [
    ("/.env", "<!DOCTYPE html><html><div id='root'></div></html>"),
    ("/.git/config", "<html><body>x</body></html>"),
    ("/.env", "API_KEY=YOUR_API_KEY_HERE\n"),
]

def main() -> int:
    tp = sum(1 for p,b in TRUE_POS if classify_fixed_path_body(p,b).get("is_content_supported"))
    tn = sum(1 for p,b in TRUE_NEG if not classify_fixed_path_body(p,b).get("is_content_supported"))
    ok = tp == len(TRUE_POS) and tn == len(TRUE_NEG)
    print(json.dumps({"true_positive":{"pass":tp,"total":len(TRUE_POS)},"true_negative":{"pass":tn,"total":len(TRUE_NEG)},"ok":ok}, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
