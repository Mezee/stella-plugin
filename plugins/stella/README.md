# STELLA Plugin Wrappers

STELLA packages the existing `stella` CLI as shared plugin wrappers for Codex and Claude Code, while keeping the runtime and skill taxonomy identical across both ecosystems.

## What This Plugin Exposes

- the existing `stella` command as the runtime surface
- operational skills that map cleanly to the current CLI
- reference-only doctrine skills for unsupported chart types
- validation-first chart workflows built around normalized JSON outputs
- parallel wrapper manifests for Codex and Claude Code

## Core CLI Surface

```bash
stella chart natal --compact
stella chart context --compact
stella timing transits --compact
stella validate claims --compact
```

## Installation

From a local clone of this repo:

```bash
./scripts/install_stella_plugin.sh
```

From a hosted git repo:

```bash
./scripts/install_stella_plugin.sh --repo https://github.com/OWNER/REPO.git
```

What the installer does:

- creates a managed virtualenv for STELLA
- installs the `stella-cli` package and launcher
- installs the Codex wrapper into `~/plugins/stella`
- installs the Claude wrapper into `~/.claude/plugins/marketplaces/stella-marketplace/plugins/stella` when Claude is present or explicitly requested
- creates or updates the local Codex and Claude marketplace metadata
- runs smoke checks and the plugin quality harness by default

Target selection:

```bash
./scripts/install_stella_plugin.sh --codex-only
./scripts/install_stella_plugin.sh --claude-only
./scripts/install_stella_plugin.sh --all
```

## Operational Skills

- `arabic-lots`
- `arabic-natal`
- `hellenistic-natal`
- `hellenistic-techniques`
- `modern-natal`
- `modern-synastry`
- `modern-techniques`
- `validation`

These are safe to use as live agent workflows because they map to the current STELLA CLI surface or to doctrine that is explicitly bounded by current commands.

## Reference-Only Skills

- `hellenistic-electional`
- `hellenistic-horary`
- `hellenistic-mundane`

These remain in the plugin for educational value, but they are doctrine-only. They must not be used to produce computed chart judgments, ranked recommendations, or validated verdicts unless matching STELLA commands are added later.

## Skill Audit Checklist

Before treating a skill as operational, check:

- does it map to an actual STELLA command?
- can STELLA validate the types of claims it encourages?
- does it instruct the agent to recommend a concrete chart judgment without computation?

If the answer to the last question is yes, the skill must be marked reference-only.

## Notes

- Vedic skills are intentionally excluded from this plugin version until they are updated to the same CLI-compliant contract.
- The `stella` CLI remains the execution engine. These wrappers add packaging, discoverability, and reusable skill routing for Codex and Claude Code.

## Quality Check

Run the repeatable plugin QA harness from the repo root:

```bash
python3 scripts/check_stella_plugin_quality.py
```

This checks plugin packaging, doctrine boundaries, CLI discoverability, core natal and validation workflows, installed-plugin sync, and currently surfaces any broken promised workflows as explicit failures.
