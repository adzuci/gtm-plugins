---
name: industrial-icp-map
description: Use when someone asks which manufacturing segments a regional industrial controls or automation company should target, or how to turn its capabilities into searchable market segments.
---

# Industrial ICP Map

Turn a controls company's capabilities into three to five ranked segments with search filters for a sales-intelligence platform.

## Inputs

Ask for anything missing; do not guess the first two.

- Geography served.
- Core services (PLC, SCADA, UL panel fabrication, controls engineering, validation, field support).
- Target company size.
- Industries already served.
- Motion: local service, project work, panel overflow, or modernization.

With no live platform access, or for a demo, read `sample-data/segments.json` in this plugin and say the result is sample data.

## Steps

1. Summarize the company's capabilities in one sentence.
2. Pick three to five segments where downtime, documentation, compliance or local support are expensive problems.
3. Write each segment as search filters: industry terms, geography, employee range, company keywords, buyer titles.
4. Check that each segment should have visible engineering, facilities, operations and manufacturing leadership.
5. Rank by pain intensity, regional fit, title density, project urgency, and whether a specific message can be written.

## Output

| Segment | Why it fits | Search filters | First buyer titles | Campaign angle |
|---|---|---|---|---|

Then three short lines: `Best first wedge`, `Segments to avoid for now`, `Validation plan`.

## Example

Request: "We build UL panels and do PLC and SCADA work within two hours of Portland, Maine. Who should we market to?"

| Segment | Why it fits | Search filters | First buyer titles | Campaign angle |
|---|---|---|---|---|
| Biotech and medical device manufacturing | Regulated plants need documented, validated controls | Maine and New Hampshire; 200-5,000 employees; GMP, validation, facilities engineering | Director Facilities and Engineering, Site Director | Validated modernization |
| Water, beverage and liquid process | SCADA visibility and fast local support matter | Same region; 50-2,000 employees; SCADA, process control | Plant Manager, Maintenance Manager | Regional response |

Best first wedge: biotech and medical device plants. Segments to avoid for now: general discrete manufacturing. Validation plan: run one company search per segment and count the accounts returned before choosing.

## Stop conditions

- This skill plans and searches only. It never enriches.
- If a step would spend credits, stop and hand off to `enrichment-plan`.
- Do not return "manufacturing" as the only segment; ask for the missing inputs instead.
- Keep real customer names, emails and phone numbers out of anything meant to be shared.
