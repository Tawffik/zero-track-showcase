# Architecture

## Dataflow

```text
hostname_targets + urls/*.txt + js/files.txt
        │
        ▼
 exposure_feed  →  urls/sensitive_files.txt + meta/exposure_feed.json
        │
        ▼
 (your probes)  →  status + body samples
        │
        ▼
 classify_body  →  disposition per path
        │
        ▼
 triage_summary →  OPEN_FIRST.md  (human)
```

## Why a feed layer?

Without it, each scanner re-implements “what is interesting?” and operators never get a single list. The feed is intentionally boring and file-based so any language/tool can consume it.

## Why dispositions?

Bug bounty noise is dominated by:

- SPA catch-all routers
- WAF challenge pages
- Placeholder configs in public examples

Classification encodes that judgment in code so CI can regression-test it.

## Scope module

`scope.py` provides helpers used conceptually before active requests. Extend allow/deny to match your program policy; default posture should be fail-closed.
