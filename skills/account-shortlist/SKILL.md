---
name: account-shortlist
description: Build a prioritized Apollo account shortlist for industrial automation, controls, panel fabrication, or manufacturing services. Use when the user asks for target accounts, big fish manufacturers, or account-level GTM recommendations.
---

# Account Shortlist

Use this skill to move from segment strategy to a concrete account list.

## Inputs

- ICP or segment map
- region
- account count target
- target company size
- whether accounts should be "big fish" or local/mid-market
- Apollo access status

If live Apollo is unavailable, use `sample-data/accounts.json` as a demo dataset and label it as sample data.

## Apollo Workflow

1. Search companies by segment, geography, employee count, and keywords.
2. For each candidate, check whether Apollo shows relevant departments or title density around:
   - Operations
   - Engineering
   - Facilities
   - Manufacturing
   - Maintenance
3. Score each account:
   - 3 points: regulated or process-heavy manufacturing
   - 3 points: visible site/facilities/manufacturing leadership
   - 2 points: regional fit
   - 2 points: credible pain tied to controls, uptime, validation, or panel capacity
4. Keep a short "why this account" note that can become outbound messaging.

## Output Format

| Rank | Account | Segment | Why target | First roles to search | Message wedge |
|---|---|---|---|---|---|

Also include:

- `Top 4 to enrich first`
- `Why these four`
- `Accounts to defer`

## Rules

- Do not over-enrich before account fit is clear.
- For public output, include account names only when acceptable and omit contact names, emails, phones, and Apollo IDs.
- If enrichment will spend credits, stop and ask for confirmation.

