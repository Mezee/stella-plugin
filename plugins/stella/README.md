# STELLA Plugin Wrappers

STELLA is organized as a Codex-first plugin with a thin skill surface: direct chart acquisition stays in the CLI, tradition agents hold doctrine and technique emphasis, and skills are reserved for genuine multi-step workflows.

## What This Plugin Exposes

- the `stella` CLI as the only execution engine
- a consolidated Hellenistic specialty workflow skill plus the shared validation skill
- plugin agents that hold tradition-specific doctrine and technique guidance
- skill-local references that load on demand
- a shared validation contract plus a Codex-only Bash hook reminder

## Codex Skills

- `hellenistic`
- `validation`

These are the only public skills. Direct natal and synastry acquisition stays in the CLI; skills exist only where the plugin adds real workflow structure.

## Required CLI

- `stella chart natal`
- `stella chart context`
- `stella chart synastry`
- `stella timing transits`
- `stella chart solar-return`
- `stella chart lunar-return`
- `stella arabic lots`
- `stella validate claims`

The skills reference these CLI calls directly. There is no separate plugin command taxonomy anymore.

## Agents

- `hellenistic`
- `modern`
- `arabic`

The agents are where tradition-specific technique emphasis lives. The Hellenistic agent contains natal, synastry, electional, horary, and mundane guidance sections instead of splitting those into separate agent files.

## Skill References

- `skills/hellenistic/references/`

References stay bundled with the skills that use them. They support the Hellenistic specialty skill and the tradition agents, but they are not plugin entrypoints themselves.

## Validation

- Shared contract: `skills/validation/SKILL.md`
- Codex-only automation: `hooks/hooks.json` + `hooks/validate_stella_bash.py`

The hook is additive. It reminds Codex Bash workflows to run `stella validate claims`, but it does not replace the shared validation skill or create false parity for Claude.

## Flow

1. A Codex workflow skill defines the outcome.
2. Direct CLI calls acquire natal, synastry, context, lot, and timing payloads.
3. A tradition agent supplies doctrine and technique guidance.
4. Use a skill only when the workflow genuinely spans multiple steps beyond a single CLI call.
5. `validation` blocks unsupported or incorrect claims.

## Installation

From the repo root:

```bash
bash scripts/install_stella_plugin.sh
```

The installer:

- installs the CLI runtime
- installs Codex and Claude wrappers
- installs the Codex Bash hook config when Codex is installed
- updates local marketplace metadata
- runs the plugin quality harness unless skipped

## Notes

- Vedic skills remain excluded from this plugin version.
- Natal and synastry are no longer duplicated as plugin skills.
- Technique guidance now lives in the agent docs, and detailed reference material now lives under the relevant skill folders.
