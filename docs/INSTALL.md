# Install and use

Paths below are relative to the repository root. The plugin lives in `plugins/industrial-gtm`.

## Claude Code, as a plugin

```text
/plugin marketplace add adzuci/gtm-plugins
/plugin install gtm-plugins@gtm-plugins
```

To try a local clone instead, run `/plugin marketplace add ./gtm-plugins` from the folder that holds the clone.

## Claude Code, as plain skills

From the project where you want the skills, with a clone of this repository beside it:

```bash
mkdir -p .claude/skills
cp -R ../gtm-plugins/plugins/industrial-gtm/skills/* .claude/skills/
```

Start a new Claude Code session so the skills are found. Copy `plugins/industrial-gtm/sample-data/` into the project too if you want the demo data.

## Codex

```bash
mkdir -p ~/.codex/skills
cp -R gtm-plugins/plugins/industrial-gtm/skills/* ~/.codex/skills/
```

## A chat project

Paste the relevant `SKILL.md` into the project instructions and attach the matching file from `plugins/industrial-gtm/sample-data/`.

Useful pairs:

- Segments and accounts: `industrial-icp-map` with `account-shortlist`
- Enrichment: `account-shortlist` with `enrichment-plan`
- Fixing a practitioner-heavy list: `decision-maker-map`

## Working safely

1. Use the sample data for demos.
2. Use live platform data only in your own signed-in workspace.
3. Say yes to a credit-spending step only after reading the count and the maximum credits.
4. Share role-level or company-level findings. Never publish direct dials, email addresses or raw contact exports.
