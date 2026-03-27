# STELLA CLI + Plugin Wrappers

STELLA is an agent-first astrology CLI with validation-first chart workflows and thin plugin wrappers for Codex and Claude Code.

Generate charts, produce AI-ready context, and validate astrological claims against structured chart data before an agent answers.

## Install In One Command

```bash
curl -fsSL https://raw.githubusercontent.com/Mezee/stella-plugin/main/scripts/install_stella_plugin.sh | bash -s -- --repo https://github.com/Mezee/stella-plugin.git
```

That installs:

- the `stella` CLI
- the Codex wrapper
- the Claude Code wrapper when Claude is present locally, or when you pass `--all`
- the shared STELLA skills and local marketplace metadata

## What This Repo Contains

- the installable `stella-cli` Python package
- the shared `plugins/stella` wrapper bundle
- a Codex plugin manifest
- a Claude Code plugin manifest and marketplace catalog
- a one-command installer for the CLI and both plugin ecosystems
- a repeatable quality harness for runtime and packaging checks

## What You Can Do With STELLA

- generate natal, context, transit, return, and synastry payloads in normalized JSON
- give agents a stable chart context block instead of brittle prose scraping
- validate structured astrology claims before returning a final answer
- reuse the same CLI runtime from shell, Codex, Claude Code, and other command-capable agents

## Install

From a local clone:

```bash
bash scripts/install_stella_plugin.sh
```

From GitHub:

```bash
curl -fsSL https://raw.githubusercontent.com/Mezee/stella-plugin/main/scripts/install_stella_plugin.sh | bash -s -- --repo https://github.com/Mezee/stella-plugin.git
```

Explicit targets:

```bash
bash scripts/install_stella_plugin.sh --codex-only
bash scripts/install_stella_plugin.sh --claude-only
bash scripts/install_stella_plugin.sh --all
```

Default behavior:

- install the CLI runtime
- install the Codex wrapper
- install the Claude wrapper when Claude is already present locally, or when `--all` or `--claude-only` is passed

## First Commands

```bash
stella --help
stella chart natal --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
stella chart context --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
```

## Quickstart

```bash
stella chart natal --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
stella chart context --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
stella timing transits --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
```

Example validation workflow:

```bash
stella chart natal --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact > chart.json
printf '%s\n' '{"chart":'\"$(cat chart.json)\"',"claims":[{"type":"ruler","subject":"Aries","value":"Mars"}]}' | stella validate claims --stdin --compact
```

## Compatibility

| Surface | Status | Notes |
| --- | --- | --- |
| `stella` CLI | Supported | Works from shell, Codex, Claude Code, Cursor, and other agents that can run commands |
| Codex plugin wrapper | Supported | Uses `plugins/stella/.codex-plugin/plugin.json` |
| Claude Code plugin wrapper | Supported | Uses `plugins/stella/.claude-plugin/plugin.json` and repo marketplace metadata |
| Cursor plugin packaging | Not first-class | Use the CLI directly |

## Why STELLA

- normalized JSON outputs for agent consumption
- validation-first workflows instead of unchecked astrological prose
- explicit operational vs reference-only skill boundaries
- one runtime surface across multiple agent ecosystems

## Plugin Wrappers

- Codex wrapper: `plugins/stella/.codex-plugin/plugin.json`
- Claude Code wrapper: `plugins/stella/.claude-plugin/plugin.json`
- Shared skills: `plugins/stella/skills`

Both wrappers package the same doctrine boundaries and the same CLI-backed workflows. The plugin layer changes by ecosystem; the execution engine does not.

## Quality Check

```bash
python3 scripts/check_stella_plugin_quality.py
```

This verifies:

- Codex and Claude wrapper manifests
- shared skill taxonomy and doctrine boundaries
- CLI discoverability
- natal, validation, and synastry workflows
- installed Codex and Claude wrapper sync where present
- local marketplace registration
