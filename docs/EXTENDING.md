# Extending Zero Track Showcase

## Add a classifier family

1. Add a regex / structure check near the other patterns in `src/zero_track/classify_body.py`.
2. Map paths in `_path_family()`.
3. Return `CONTENT_SUPPORTED` only when the body matches expected structure **and** is not SPA HTML.
4. Add a fixture line under `examples/sample_results/info_disclosure/fixtures.jsonl`.
5. Add a unit test under `tests/`.

## Add an exposure feed pattern

Edit `SENSITIVE_RE` / `JUICY_EXT` in `exposure_feed.py`. Prefer precision over dumping every URL.

## Add a network probe stage (your responsibility)

```python
# pseudocode — you implement HTTP; always scope-check first
from zero_track.scope import ...  # use helpers before requests
```

Rules:

- Cap budgets (e.g. max 100 probes).
- Store status + body sample + disposition JSONL.
- Never mark `CONFIRMED` from automation alone.

## Keep the CV signal honest

Document **tradeoffs** in PRs: what you reject as noise, what remains a lead, what still needs a human.
