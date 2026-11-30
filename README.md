# Zero Track Showcase

**A real, extensible skeleton** of an *authorized* recon → exposure-classification → triage pipeline.

Built so another engineer can **clone, run, understand the design decisions, and extend stages** — not a one-page AI demo with empty folders.

> **Authorization required.** Only use against systems you own or are explicitly allowed to test.

---

## Why this exists

Most “bug bounty automation” repos on GitHub are either:

1. A giant shell script of tools with no evidence model, or  
2. A thin README with nothing runnable behind it.

This showcase focuses on the hard parts that actually matter in practice:

| Problem | Approach here |
|---------|----------------|
| SPA returns 200 for `/.env` | Body **classification** — reject HTML catch-alls |
| Status code ≠ vulnerability | Dispositions: `CONTENT_SUPPORTED`, `SPA_CATCHALL`, `PLACEHOLDER_ONLY`, … |
| Recon files are scattered | **Exposure feed** consolidates sensitive candidates |
| Operators drown in noise | **Triage summary** — “open first” leads only |
| Scope mistakes | **Scope helpers** for host/URL allow logic |

**Nothing is auto-confirmed as a vulnerability.** Leads are for human review.

---

## Quick start (no network scan)

```bash
git clone https://github.com/Tawffik/zero-track-showcase.git
cd zero-track-showcase

python3 -m venv .venv && source .venv/bin/activate
pip install -e .
pip install pytest

# Offline demo on synthetic fixtures
python -m zero_track.pipeline_demo --results-dir examples/sample_results

# Classifier self-check + benchmark
python scripts/classify_info_disclosure_body.py
python scripts/benchmark_exposure_matchers.py

pytest -q
```

Open:

- `examples/sample_results/meta/triage_summary.json`
- `examples/sample_results/triage/OPEN_FIRST.md`

---

## Repository map

```text
src/zero_track/
  scope.py              # host/URL scope helpers
  classify_body.py      # response-body dispositions (Nuclei-aligned ideas)
  exposure_feed.py      # recon artifacts → sensitive candidate list
  pipeline_demo.py      # offline orchestration: feed → classify → triage

scripts/                # CLI entry convenience + matcher benchmark
examples/sample_results # synthetic authorized-looking fixtures
docs/                   # architecture + how to extend
tests/                  # regression for classifier / feed / demo
.github/workflows/      # CI runs tests only (no live targets)
```

---

## Core idea: dispositions, not hype

```text
GET /.env  →  200 + HTML SPA     →  SPA_CATCHALL      (not a finding)
GET /.env  →  API_KEY=changeme   →  PLACEHOLDER_ONLY  (weak)
GET /.git/config → [core]…       →  CONTENT_SUPPORTED (lead for review)
```

This is the difference between “tool printed a path” and “tool understood the body.”

---

## Extend it (for contributors / learners)

1. **Add a path family** in `classify_body.py` (`_path_family` + matcher).  
2. **Add a feed rule** in `exposure_feed.py` (`SENSITIVE_RE`).  
3. **Add a stage** after feed in `pipeline_demo.py` (e.g. write your own probe adapter).  
4. Keep **scope checks** before any network code you add.  
5. Keep **`never_confirmed: true`** until a human validates.

See [docs/EXTENDING.md](docs/EXTENDING.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## Design principles

1. **Scope first** — fail closed when authorization is unclear.  
2. **Evidence over status codes.**  
3. **Stage outputs are files** — other stages consume them (dataflow, not one mega-script).  
4. **Phase honesty** — empty results are not “clean”.  
5. **Human in the loop** for anything called a vulnerability.

---

## What is *not* in this public repo

The full multi-stage production workflow, private target lists, run artifacts, and operational secrets stay in a **private** repository. This public tree is the **architecture + runnable core** you can study and fork.

---

## License

MIT. Use responsibly.

## Author

**Tawfik Soliman** ([Tawffik](https://github.com/Tawffik)), cybersecurity student. Part of the [Web & API Pentest Portfolio](https://github.com/Tawffik/web-api-pentest-portfolio) and the [Zero Track Blog](https://tawffik.github.io/blog/).
