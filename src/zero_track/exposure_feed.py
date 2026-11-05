"""Build sensitive/juicy URL candidates from prior recon artifacts.

Design intent:
  Recon stages produce many files. Operators need ONE feed of high-value
  paths before bounded probing. This module is the glue layer — not a scanner.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Iterable
from urllib.parse import urlparse

SENSITIVE_RE = re.compile(
    r"(?i)("
    r"/\.env|/\\.git|/backup|/phpinfo|/actuator|/swagger|/api-docs|/openapi|"
    r"/\.aws|/credentials|/dump|/database|/wp-config|/docker-compose|"
    r"/\.map$|/config\.json|/config\.properties"
    r")"
)
JUICY_EXT = re.compile(r"(?i)\.(env|sql|bak|old|zip|tar|gz|map|yml|yaml|properties)(\?|$)")


def _lines(path: Path, limit: int = 50_000) -> list[str]:
    if not path.is_file():
        return []
    out: list[str] = []
    with path.open(encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f):
            if i >= limit:
                break
            s = line.strip()
            if s and not s.startswith("#"):
                out.append(s)
    return out


def collect_urls(results_dir: Path) -> list[str]:
    files = [
        "urls/all.txt",
        "urls/wayback.txt",
        "urls/gau.txt",
        "urls/priority_high.txt",
        "js/files.txt",
        "js_deep/linkfinder_urls.txt",
    ]
    seen: set[str] = set()
    ordered: list[str] = []
    for rel in files:
        for u in _lines(results_dir / rel):
            if u not in seen:
                seen.add(u)
                ordered.append(u)
    return ordered


def is_sensitive(url: str) -> bool:
    path = urlparse(url).path if "://" in url else url
    return bool(SENSITIVE_RE.search(path) or JUICY_EXT.search(path))


def build_feed(results_dir: Path, cap: int = 5000) -> dict:
    urls = collect_urls(results_dir)
    sensitive = [u for u in urls if is_sensitive(u)][:cap]
    # Seed misconfig paths on live hosts when archives are empty
    hosts = _lines(results_dir / "live" / "hostname_targets.txt", limit=50)
    seeds: list[str] = []
    seed_paths = ["/.env", "/.git/config", "/actuator/env", "/swagger-ui.html"]
    if len(sensitive) < 5:
        for h in hosts[:20]:
            h = h.rstrip("/")
            if not h.startswith("http"):
                h = "https://" + h
            for p in seed_paths:
                seeds.append(h + p)
    all_sensitive = list(dict.fromkeys(sensitive + seeds))[:cap]

    out_dir = results_dir / "urls"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "sensitive_files.txt").write_text("\n".join(all_sensitive) + ("\n" if all_sensitive else ""), encoding="utf-8")
    meta = {
        "schema": "zero_track.exposure_feed.v1",
        "input_urls": len(urls),
        "sensitive_count": len(all_sensitive),
        "seeded_from_live": len(seeds) > 0,
        "never_confirmed": True,
    }
    (results_dir / "meta").mkdir(parents=True, exist_ok=True)
    (results_dir / "meta" / "exposure_feed.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    return meta


def main(argv: Iterable[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build exposure feed from recon artifacts")
    ap.add_argument("--results-dir", required=True)
    ap.add_argument("--cap", type=int, default=5000)
    args = ap.parse_args(list(argv) if argv is not None else None)
    meta = build_feed(Path(args.results_dir), cap=args.cap)
    print(json.dumps(meta))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
