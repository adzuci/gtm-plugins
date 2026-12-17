# Apollo Industrial GTM Plugin

Public example plugin showing how a regional industrial controls and automation company can use Apollo with Claude to find the right manufacturing accounts, enrich them responsibly, and map decision makers without exposing private customer data.

> This is an unofficial personal example. It is not affiliated with, endorsed by or sponsored by Apollo.io or the author's employer, and the views and examples are the author's own.

The example company is masked as **Example Industrial Controls Co.** The strategy is adapted from a private session about an industrial controls firm with PLC, SCADA, UL panel fabrication, and automation support capabilities. No emails, phone numbers, private company notes, or raw Apollo records are included.

## What This Repo Contains

- `gtm-page/index.html` - GTME-style single-page GTM guide.
- `skills/industrial-icp-map` - Claude skill for choosing target manufacturing segments.
- `skills/account-shortlist` - Claude skill for building a prioritized account list in Apollo.
- `skills/enrichment-plan` - Claude skill for deciding what to enrich and when to spend credits.
- `skills/decision-maker-map` - Claude skill for finding senior/site decision makers instead of practitioner-only contacts.
- `sample-data/` - sanitized sample account, segment, and persona data.
- `docs/shareable-gtm-brief.md` - directly shareable GTM brief.
- `.claude-plugin/plugin.json` - Claude plugin metadata.
- `.codex-plugin/plugin.json` - Codex plugin metadata for compatible plugin loaders.

## Install In Claude Code

Copy the skills into a Claude Code project:

```bash
mkdir -p .claude/skills
cp -R skills/* .claude/skills/
```

Then ask Claude:

```text
Use industrial-icp-map and account-shortlist to build a target account list for a regional automation integrator.
```

## Install As A Plugin

Use the plugin folder with a Claude plugin loader that understands `.claude-plugin/plugin.json`, or install the skills individually as filesystem skills. Each skill is self-contained.

## Apollo Usage Pattern

1. Start with the company's real capabilities, not a generic ICP.
2. Pick manufacturing categories where downtime, documentation, controls reliability, and local support matter.
3. Use Apollo to validate account and title density before committing to the motion.
4. Enrich companies before people, and ask before spending credits.
5. Search for senior/site leadership first. Treat controls engineers and validation roles as influencers unless the user explicitly asks for implementers.

## Public Data Policy

This repository intentionally excludes:

- emails
- phone numbers
- full contact exports
- private session transcript text
- the original company name
- account notes that imply a private customer relationship

Public company names in the sample data are used only as example target accounts for a generic industrial automation motion.

