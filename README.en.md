# Khazix Skills — Traditional Chinese (Taiwan) Localization

[![Validate skills](https://github.com/tboydar/khazix-skills-zh-tw/actions/workflows/validate.yml/badge.svg)](https://github.com/tboydar/khazix-skills-zh-tw/actions/workflows/validate.yml)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Visual%20Guide-0EA5E9?style=flat-square)](https://tboydar.github.io/khazix-skills-zh-tw/visual-guide.html)

<img src="./docs/assets/khazix-hero.svg" alt="Khazix Skills 台灣正體中文版：六個 MIT 授權的 Agent Skill" width="100%">

This repository is an unofficial **zh-TW (Traditional Chinese, Taiwan)** localization of [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills), based on upstream commit `ccc441b85914c02d72455ab00bbe0e79b755dcb3`.

The primary documentation is written in Traditional Chinese. See [README.md](./README.md) for the full description and installation instructions. For Mermaid diagrams, charts, captions, and the original SVG icons, see the [visual guide](./docs/visual-guide.md) (written in Traditional Chinese), also available as an [online rendered page](https://tboydar.github.io/khazix-skills-zh-tw/visual-guide.html). Release notes and localization revisions are recorded in [CHANGELOG.md](./CHANGELOG.md).

## Included skills

Six MIT-licensed skills are localized and maintained here:

- `agent-cast` — multi-model collaboration for coding assistants
- `leader` — turns a rough idea into a clear, executable goal
- `storage-analyzer` — read-only disk analysis with an interactive local HTML report
- `neat-freak` — reconciles project docs, agent rules, and memory after a task
- `hv-analysis` — horizontal/vertical research reports exported as PDF or Markdown
- `khazix-writer` — long-form writing in the author's voice, adapted for Taiwan readers

Install a single skill from this repository:

```text
https://github.com/tboydar/khazix-skills-zh-tw/tree/main/<skill-name>
```

Or install all six as a Claude Code / Codex plugin:

```text
/plugin marketplace add tboydar/khazix-skills-zh-tw
/plugin install khazix-skills-zh-tw@khazix-skills-zh-tw
```

```bash
codex plugin marketplace add tboydar/khazix-skills-zh-tw
codex plugin add khazix-skills-zh-tw@khazix-skills-zh-tw
```

## What was localized

- Documentation, skill instructions, references, scripts, and user-facing messages use Taiwan terminology and Traditional Chinese.
- Tests, fixtures, and `tests/evals/neat-freak` assertions were updated together with the translated strings.
- Platform descriptions and colloquial expressions were adapted for Taiwan readers; the original author's methodology and examples are preserved.
- Terminology was checked against public web references using Felo Search and Keenable. No API keys, MCP configuration, or local environment files are included in this repository.

## Excluded skill: `aihot`

Upstream `aihot/` is an independent mirror of AIHOT's official release files with its own license that does not permit public mirroring, translation, redistribution, or manifest recomputation. It is intentionally absent from this repository, the marketplace plugin, and CI. Use the [upstream `aihot/` directory](https://github.com/KKKKhazix/khazix-skills/tree/main/aihot) or [AIHOT's official documentation](https://aihot.news/aihot-skill/README.md) instead.

## License and credit

The original `LICENSE` and copyright notice are preserved unchanged. Original work © 2026 數字生命卡茲克 (KKKKhazix), original author. zh-TW localization maintained by [tboydar](https://github.com/tboydar) under the same MIT License.