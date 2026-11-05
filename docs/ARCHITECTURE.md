# Architecture overview

## Goals

- Reliable **authorized** recon automation on CI
- High-signal **information-disclosure / misconfiguration candidates**
- Operator-readable triage (what to open first)
- Minimal false confidence (no auto-confirmed vulns from path/status alone)

## Stages (conceptual)

| Stage | Output | Notes |
|-------|--------|--------|
| Scope gate | allowlist | Blocks out-of-scope active requests |
| Discovery | host list | Subdomains; ASN optional |
| Live probe | live hosts | Fingerprints, not vulns |
| URL / JS | url sets | Archives + crawlers when available |
| Exposure feed | sensitive candidates | Paths/extensions of interest |
| Bounded probes | status + body sample | Budget-capped |
| Classification | disposition | CONTENT_SUPPORTED / SPA / … |
| Triage | desks / gates | Human prioritization |

## Classification dispositions (demo)

| Disposition | Meaning |
|-------------|---------|
| `CONTENT_SUPPORTED` | Body matches expected structure (e.g. git config markers) — still a **lead**, not confirmed |
| `SPA_CATCHALL` | Generic HTML app shell — not an exposure |
| `PLACEHOLDER_ONLY` | Env-like keys with placeholder values |
| `PATH_LEAD` | Path interesting but body unavailable |
| `INCONCLUSIVE` | Needs human review |

## What stays private

- Full multi-hundred-step workflow
- Operational tokens, runners, Discord, target lists
- Internal audit ledgers and run artifacts
- Aggressive active engines and custom packs used in production runs
