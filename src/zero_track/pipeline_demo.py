"""Offline demo pipeline: feed → classify fixtures → triage summary.

No network. Safe to run in CI and on a laptop. Extend stages by registering
callables in STAGE_ORDER.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from zero_track.exposure_feed import build_feed
from zero_track.classify_body import classify_fixed_path_body


def run_demo(results_dir: Path) -> dict:
    results_dir.mkdir(parents=True, exist_ok=True)
    feed = build_feed(results_dir)

    # Classify any recorded probe bodies under info_disclosure/fixtures.jsonl
    fixtures = results_dir / "info_disclosure" / "fixtures.jsonl"
    classified = []
    if fixtures.is_file():
        for line in fixtures.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            clf = classify_fixed_path_body(row.get("path", "/"), row.get("body"), content_type=row.get("content_type"))
            classified.append({
                "path": row.get("path"),
                "disposition": clf["disposition"],
                "is_content_supported": clf["is_content_supported"],
                "reasons": clf.get("reasons", [])[:4],
            })

    content_hits = [c for c in classified if c["is_content_supported"]]
    spa = [c for c in classified if c["disposition"] == "SPA_CATCHALL"]

    triage = {
        "schema": "zero_track.triage_summary.v1",
        "feed": feed,
        "classified": len(classified),
        "content_supported": len(content_hits),
        "spa_rejected": len(spa),
        "open_first": content_hits[:10],
        "never_confirmed": True,
        "operator_note": "CONTENT_SUPPORTED is a lead for human review — not a confirmed vulnerability.",
    }
    out = results_dir / "meta" / "triage_summary.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(triage, indent=2) + "\n", encoding="utf-8")

    md = results_dir / "triage" / "OPEN_FIRST.md"
    md.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Open first (demo)",
        "",
        "Leads only — not confirmed findings.",
        "",
    ]
    if not content_hits:
        lines.append("_No CONTENT_SUPPORTED rows in fixtures._")
    for c in content_hits:
        lines.append(f"- `{c['path']}` — {c['disposition']} — {', '.join(c['reasons'])}")
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return triage


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results-dir", default="examples/sample_results")
    args = ap.parse_args()
    t = run_demo(Path(args.results_dir))
    print(json.dumps({k: t[k] for k in ("classified", "content_supported", "spa_rejected", "never_confirmed")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
