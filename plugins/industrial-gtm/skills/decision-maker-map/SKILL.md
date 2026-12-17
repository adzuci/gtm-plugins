---
name: decision-maker-map
description: Use when someone asks for buyers, decision makers, site leaders or budget holders at target manufacturing accounts, or when a people list is mostly engineers and practitioners.
---

# Decision Maker Map

Rank the roles that own budget at each account, and keep practitioners as influencers rather than the first people to contact.

## Inputs

- Accounts to map (from `account-shortlist` or the user).
- What is being sold (controls modernization, panel capacity, SCADA work, field support).
- An existing people list, if there is one to correct.
- Whether live platform access is available. Without it, read `sample-data/personas.json` in this plugin and say the result is sample data.

## Search order

1. Site and operations leadership: Site Director, General Manager, VP Operations, Executive Director Operations, Director Operations.
2. Engineering and facilities leadership: Director of Engineering, Head of Engineering Services, Director Facilities and Engineering, Director Manufacturing Engineering.
3. Maintenance and reliability leadership: Facilities and Maintenance Director, Reliability Manager, Maintenance Engineering Manager.
4. Technical influencers: Controls Engineer, Automation Engineer, Validation Engineer, Instrumentation and Controls Engineer.

## Scoring

- 5: owns site, operations, facilities, engineering or manufacturing budget
- 4: director with relevant engineering or operations scope
- 3: manager with technical ownership and vendor influence
- 2: practitioner or individual contributor
- 1: unclear relevance

## Output

| Account | Decision-maker role | Score | Why they matter | Influencer roles | Recommended first message |
|---|---|---|---|---|---|

Role-level by default. Add names only when the user asks for a private working list.

## Example

Request: "My list for Harborline Biologics is all validation engineers. Who actually buys?"

> The first pass is too implementer-heavy for a decision-maker list. I am moving up to site, operations, facilities and engineering leadership and keeping controls roles as influencers.

| Account | Decision-maker role | Score | Why they matter | Influencer roles | Recommended first message |
|---|---|---|---|---|---|
| Harborline Biologics | Head of Engineering Services | 5 | Owns controls projects and vendor selection | Validation Engineer, Automation Engineer | Validated modernization with audit-ready documentation |
| Harborline Biologics | Director of Operations | 5 | Owns uptime and can sponsor across functions | Maintenance Engineering Manager | Downtime from aging PLC and SCADA systems |

(Sample data; the account is fictional.)

## Stop conditions

- Searching titles is planning. Revealing emails or phone numbers spends credits: stop, state the count and the maximum credits, and wait for a yes (see `enrichment-plan`).
- No role scoring 4 or 5 at an account: say so and suggest deferring the account rather than padding the list with practitioners.
- Never put emails, phone numbers or named people in anything meant to be shared.
