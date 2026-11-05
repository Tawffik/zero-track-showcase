# Zero Track Showcase

**Public portfolio / architecture showcase** of an *authorized* reconnaissance and exposure-classification pipeline.

> This repository is a **sanitized subset** for CV and technical discussion.
> The full operational system lives in a **private** repository and is not mirrored here.

## What this is

A design-level view of how to structure a GitHub Actions–based pipeline that:

1. Respects **authorized scope** before any active request
2. Builds an attack-surface map (hosts → URLs → JS)
3. Classifies fixed-path responses conservatively (`CONTENT_SUPPORTED` vs SPA / WAF noise)
4. Produces **operator triage** artifacts — not auto-confirmed vulnerabilities

## What this is not

- Not a turnkey bug-bounty scanner for arbitrary targets
- Not a dump of private playbooks, run history, or secrets
- Not permission to scan systems you do not own or are not authorized to test

**Only test assets you are authorized to assess.**

## Architecture (high level)

```text
Authorized scope
    → discovery (subdomains / optional ASN)
    → live surface
    → URL + JS collection
    → exposure feed (sensitive path candidates)
    → bounded probes + body classification
    → triage desks / quality gates
    → human review
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Public demo code

| Path | Purpose |
|------|---------|
| `scripts/classify_info_disclosure_body.py` | Conservative response-body classifier (demo) |
| `scripts/benchmark_exposure_matchers.py` | Offline precision check on fixtures |
| `tests/` | Unit tests for classification |
| `examples/fixtures/` | Synthetic bodies (no real target data) |
| `.github/workflows/ci-demo.yml` | CI that runs **tests only** |

## Run the demo locally

```bash
python3 scripts/classify_info_disclosure_body.py
python3 scripts/benchmark_exposure_matchers.py
python3 -m pytest tests/ -q
```

## Design principles

- **Scope first** — fail closed when target/scope is unclear
- **Evidence over status codes** — HTML catch-alls are not exposures
- **Never auto-CONFIRMED** — leads require human validation
- **Phase honesty** — EMPTY ≠ CLEAN; ERROR stays ERROR
- **Separation** — private ops repo vs public architecture showcase

## License

MIT — see [LICENSE](LICENSE).

## Author

Portfolio work by [Tawffik](https://github.com/Tawffik).
