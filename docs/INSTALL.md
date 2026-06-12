# Install And Use

## Claude Code

```bash
mkdir -p .claude/skills
cp -R skills/* .claude/skills/
```

Restart Claude Code or start a new session so skills are discovered.

## Claude Chat

Open a skill folder, paste the relevant `SKILL.md` into project instructions, and attach the relevant sample data file from `sample-data/`.

Recommended bundles:

- ICP and account planning: `industrial-icp-map` + `account-shortlist`
- Enrichment workflow: `account-shortlist` + `enrichment-plan`
- Buyer list cleanup: `decision-maker-map`

## Claude Plugin Loader

Install this repository as a folder plugin where `.claude-plugin/plugin.json` is supported.

## Public-Safe Workflow

1. Use sample data for demos.
2. Use live Apollo only inside an authenticated private workspace.
3. Export public summaries as role-level or company-level findings.
4. Never publish direct dials, email addresses, or raw contact exports.

