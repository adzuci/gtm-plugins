---
name: account-shortlist
description: Use when someone asks for a ranked list of target manufacturing accounts for an industrial controls, automation or panel fabrication company.
---

# Account Shortlist

Turn a segment map into a scored account list and name the few accounts worth enriching first.

## Inputs

- Segment map (from `industrial-icp-map` or the user).
- Region.
- How many accounts to return (default 10).
- Target company size, and whether to favor large accounts or local mid-market ones.
- Whether live platform access is available.

With no live access, read `sample-data/accounts.json` in this plugin. Those accounts are fictional; label the output as sample data.

## Steps

1. Search companies by segment, geography, employee count and keywords. Search does not spend enrichment credits; if the platform says a step will, stop.
2. For each candidate, check for visible operations, engineering, facilities, manufacturing and maintenance titles.
3. Score each account out of 10:
   - 3: regulated or process-heavy manufacturing
   - 3: visible site, facilities or manufacturing leadership
   - 2: regional fit
   - 2: credible pain tied to controls, uptime, validation or panel capacity
4. Write one "why this account" line per account that could open an outbound message.

## Output

| Rank | Account | Segment | Score | Why target | First roles to search | Message wedge |
|---|---|---|---|---|---|---|

Then: `Top 4 to enrich first`, `Why these four`, `Accounts to defer`.

## Example

Request: "Give me five target accounts from the sample data for a New England controls integrator."

| Rank | Account | Segment | Score | Why target | First roles to search | Message wedge |
|---|---|---|---|---|---|---|
| 1 | Harborline Biologics | Biopharma CDMO | 10 | Process-heavy regulated plant | Head of Engineering Services, Director of Operations | Validated modernization |
| 2 | Northwind Diagnostics | Diagnostics manufacturing | 9 | Regional footprint, facilities leadership visible | Director of Engineering, VP Operations | Controls reliability |

Top 4 to enrich first: the four highest scores. Accounts to defer: any account scoring under 6. (Sample data; all accounts are fictional.)

## Stop conditions

- This skill does not enrich. Name the batch and hand off to `enrichment-plan`.
- If any step would spend credits, stop, state the count and the maximum credits, and wait for a yes.
- Omit contact names, emails, phone numbers and record IDs from anything meant to be shared.
