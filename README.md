> Unofficial personal example written against the Apollo.io sales-intelligence platform. Not affiliated with, endorsed by or sponsored by Apollo.io or any other company; the views and examples are the author's own.

# GTM Plugins

A small collection of example go-to-market plugins for Claude Code and Codex. It holds one plugin so far.

**Industrial GTM** (`plugins/industrial-gtm`) shows how a regional industrial controls company can use a sales-intelligence platform with Claude to pick target manufacturing accounts, enrich them without wasting credits, and map senior decision makers.

| Skill | Use it when you want |
|---|---|
| `industrial-icp-map` | Ranked manufacturing segments with search filters |
| `account-shortlist` | A scored list of target accounts |
| `enrichment-plan` | An enrichment order with a credit ceiling and a stop/go question |
| `decision-maker-map` | Budget owners first, practitioners as influencers |

## Who it is for

Sales, marketing and revenue operations people at industrial services companies, and anyone who wants a worked example of skills that plan before they spend.

## The credit-safety rule

Searching and planning are free. Enrichment spends credits. Before any step that spends credits, the skills state how many records and the maximum credits, then wait for an explicit yes. One yes covers one batch. No yes, no spend.

## Install

### Claude Code

Inside Claude Code:

```text
/plugin marketplace add adzuci/gtm-plugins
/plugin install gtm-plugins@gtm-plugins
```

Or from a shell:

```bash
claude plugin marketplace add adzuci/gtm-plugins
claude plugin install gtm-plugins@gtm-plugins
```

Skills then appear as `/gtm-plugins:industrial-icp-map` and so on.

To use the skills without the plugin system, copy them into a project:

```bash
git clone https://github.com/adzuci/gtm-plugins.git
mkdir -p .claude/skills
cp -R gtm-plugins/plugins/industrial-gtm/skills/* .claude/skills/
```

### Codex

Copy the same skill folders into your Codex skills directory and start a new session:

```bash
git clone https://github.com/adzuci/gtm-plugins.git
mkdir -p ~/.codex/skills
cp -R gtm-plugins/plugins/industrial-gtm/skills/* ~/.codex/skills/
```

`plugins/industrial-gtm/.codex-plugin/plugin.json` carries the plugin metadata for loaders that read it.

More detail, including use in a chat project, is in [docs/INSTALL.md](docs/INSTALL.md).

## Example prompts

```text
Use industrial-icp-map: we build UL panels and do PLC and SCADA work within two hours of Portland, Maine. Which segments should we target?
```

```text
Use account-shortlist with the sample data to rank ten target accounts and name the four to enrich first.
```

```text
Use enrichment-plan for those four accounts with a 40-credit budget, then decision-maker-map for the top one.
```

## What is in the repository

- `.claude-plugin/marketplace.json` - marketplace manifest listing the plugins.
- `plugins/industrial-gtm/skills/` - the four skills.
- `plugins/industrial-gtm/sample-data/` - fictional segments, accounts and personas.
- `gtm-page/index.html` - one-page guide, also served from `index.html`.
- `docs/shareable-gtm-brief.md` - the same playbook as a brief.
- `scripts/validate.py` and `tests/` - checks for the JSON, the skills and the pages.

## Sample data

Every company in the sample data and docs is fictional and uses a reserved `.example` domain. The example company is `Example Industrial Controls Co.` There are no emails, phone numbers, named people or platform exports here, and none should be added.

## Checks

```bash
python3 scripts/validate.py
python3 -m unittest discover tests
```

## License

MIT. See [LICENSE](LICENSE).
