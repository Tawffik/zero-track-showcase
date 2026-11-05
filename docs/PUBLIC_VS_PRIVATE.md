# Public vs private boundary

Inspired by common portfolio / CTF publish practices: **private holds ops; public holds narrative + safe demos**.

## Must not appear in public

- API tokens, PATs, webhooks
- Real program targets and scope lists with client data
- Full offensive workflow YAML used in production
- Run artifacts / reports from live programs
- Internal Notion/audit notes and engineering ledgers
- Anything that enables careless scanning of third parties

## Safe for public

- Architecture diagrams and stage descriptions
- Synthetic fixtures and unit tests
- Conservative classifiers with public-style matchers (e.g. structural git config checks)
- MIT-licensed demo scripts
- Explicit authorization and scope warnings in README

## How recruiters should read this

This showcase demonstrates **systems thinking**: scope integrity, evidence quality, phase health, and triage — not a claim of automated bounty payouts.
