#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


REPO_ROOT = Path(__file__).resolve().parents[1]
REPO_PLUGIN = REPO_ROOT / "plugins" / "stella"
REPO_CODEX_MANIFEST = REPO_PLUGIN / ".codex-plugin" / "plugin.json"
REPO_CLAUDE_MANIFEST = REPO_PLUGIN / ".claude-plugin" / "plugin.json"
REPO_CLAUDE_MARKETPLACE = REPO_ROOT / ".claude-plugin" / "marketplace.json"
REPO_CODEX_HOOK_TEMPLATE = REPO_PLUGIN / "hooks" / "hooks.json"
REPO_CODEX_HOOK_SCRIPT = REPO_PLUGIN / "hooks" / "validate_stella_bash.py"

HOME_CODEX_PLUGIN = Path.home() / "plugins" / "stella"
HOME_CODEX_MARKETPLACE = Path.home() / ".agents" / "plugins" / "marketplace.json"
HOME_CODEX_HOOKS = Path.home() / ".codex" / "hooks.json"
HOME_CLAUDE_MARKETPLACE_ROOT = Path.home() / ".claude" / "plugins" / "marketplaces" / "stella-marketplace"
HOME_CLAUDE_PLUGIN = HOME_CLAUDE_MARKETPLACE_ROOT / "plugins" / "stella"
HOME_CLAUDE_MARKETPLACE = HOME_CLAUDE_MARKETPLACE_ROOT / ".claude-plugin" / "marketplace.json"
HOME_CLAUDE_SETTINGS = Path.home() / ".claude" / "settings.json"

BIRTH_ARGS = [
    "--name",
    "Avery Example",
    "--date",
    "1990-06-15",
    "--time",
    "14:30",
    "--lat",
    "40.7128",
    "--lng",
    "-74.0060",
    "--tz",
    "America/New_York",
]

PARTNER_ARGS = [
    "--name2",
    "Jordan Example",
    "--date2",
    "1992-02-02",
    "--time2",
    "13:00",
    "--lat2",
    "34.0522",
    "--lng2",
    "-118.2437",
    "--tz2",
    "America/Los_Angeles",
]

EXPECTED_AGENT_FILES = [
    "hellenistic.md",
    "modern.md",
    "arabic.md",
]

EXPECTED_SHARED_SKILLS = [
    "hellenistic/SKILL.md",
    "validation/SKILL.md",
]

EXPECTED_REFERENCE_FILES = [
    ("hellenistic", "references/techniques/sect-evaluation.md"),
    ("hellenistic", "references/natal-houses/h1-house.md"),
]

REMOVED_TECHNIQUE_SKILLS = [
    REPO_PLUGIN / "skills" / "techniques-traditional" / "SKILL.md",
    REPO_PLUGIN / "skills" / "techniques-timing" / "SKILL.md",
    REPO_PLUGIN / "skills" / "techniques-relationship" / "SKILL.md",
    REPO_PLUGIN / "skills" / "hellenistic-techniques" / "SKILL.md",
    REPO_PLUGIN / "skills" / "modern-techniques" / "SKILL.md",
]

REMOVED_REDUNDANT_SKILLS = [
    REPO_PLUGIN / "skills" / "hellenistic-natal" / "SKILL.md",
    REPO_PLUGIN / "skills" / "modern-natal" / "SKILL.md",
    REPO_PLUGIN / "skills" / "arabic-natal" / "SKILL.md",
    REPO_PLUGIN / "skills" / "modern-synastry" / "SKILL.md",
    REPO_PLUGIN / "skills" / "natal-chart" / "SKILL.md",
    REPO_PLUGIN / "skills" / "arabic-lots" / "SKILL.md",
    REPO_PLUGIN / "skills" / "natal" / "SKILL.md",
    REPO_PLUGIN / "skills" / "synastry" / "SKILL.md",
]

REMOVED_LEGACY_DIRECTORIES = [
    REPO_PLUGIN / "doctrine",
    REPO_PLUGIN / "skills" / "hellenistic-electional",
    REPO_PLUGIN / "skills" / "hellenistic-horary",
    REPO_PLUGIN / "skills" / "hellenistic-mundane",
    REPO_PLUGIN / "skills" / "hellenistic-natal",
    REPO_PLUGIN / "skills" / "modern-natal",
    REPO_PLUGIN / "skills" / "arabic-natal",
    REPO_PLUGIN / "skills" / "modern-synastry",
    REPO_PLUGIN / "skills" / "modern-techniques",
    REPO_PLUGIN / "skills" / "hellenistic-techniques",
    REPO_PLUGIN / "skills" / "natal-chart",
    REPO_PLUGIN / "skills" / "arabic-lots",
    REPO_PLUGIN / "skills" / "natal",
    REPO_PLUGIN / "skills" / "synastry",
    REPO_PLUGIN / "skills" / "techniques-traditional",
    REPO_PLUGIN / "skills" / "techniques-timing",
    REPO_PLUGIN / "skills" / "techniques-relationship",
]


@dataclass
class CheckResult:
    name: str
    status: str
    detail: str


def pass_result(name: str, detail: str) -> CheckResult:
    return CheckResult(name=name, status="PASS", detail=detail)


def fail_result(name: str, detail: str) -> CheckResult:
    return CheckResult(name=name, status="FAIL", detail=detail)


def skip_result(name: str, detail: str) -> CheckResult:
    return CheckResult(name=name, status="SKIP", detail=detail)


def run_command(args: list[str], input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=REPO_ROOT,
        text=True,
        input=input_text,
        capture_output=True,
    )


def run_json(args: list[str], input_text: str | None = None) -> dict:
    proc = run_command(args, input_text=input_text)
    if proc.returncode != 0:
        stderr = proc.stderr.strip()
        stdout = proc.stdout.strip()
        output = stderr or stdout or f"exit code {proc.returncode}"
        raise RuntimeError(output)
    return json.loads(proc.stdout)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> dict:
    return json.loads(read_text(path))


def diff_paths(left: Path, right: Path) -> subprocess.CompletedProcess[str]:
    return run_command(["diff", "-ru", str(left), str(right)])


def check_codex_manifest_assets() -> CheckResult:
    name = "codex_manifest_assets"
    manifest = load_json(REPO_CODEX_MANIFEST)
    interface = manifest["interface"]
    composer_icon = REPO_PLUGIN / interface["composerIcon"].removeprefix("./")
    logo = REPO_PLUGIN / interface["logo"].removeprefix("./")
    missing = [str(path) for path in (composer_icon, logo) if not path.exists()]
    if missing:
        return fail_result(name, f"Missing asset files: {', '.join(missing)}")
    return pass_result(
        name,
        f"Codex manifest parses and points to existing assets: {composer_icon.name}, {logo.name}.",
    )


def check_claude_manifest() -> CheckResult:
    name = "claude_manifest"
    manifest = load_json(REPO_CLAUDE_MANIFEST)
    required = {
        "name",
        "version",
        "description",
        "author",
        "homepage",
        "repository",
        "license",
        "keywords",
        "agents",
    }
    missing = sorted(required - manifest.keys())
    if missing:
        return fail_result(name, f"Claude manifest is missing fields: {', '.join(missing)}.")
    if manifest["name"] != "stella":
        return fail_result(name, f"Unexpected Claude manifest name: {manifest['name']}.")
    if not (REPO_PLUGIN / manifest["agents"].removeprefix("./")).is_dir():
        return fail_result(name, "Claude manifest agents path does not exist.")
    return pass_result(name, "Claude manifest parses and exposes the expected shared STELLA metadata.")


def check_claude_marketplace() -> CheckResult:
    name = "claude_marketplace"
    marketplace = load_json(REPO_CLAUDE_MARKETPLACE)
    plugins = marketplace.get("plugins", [])
    if marketplace.get("name") != "stella-marketplace":
        return fail_result(name, f"Unexpected Claude marketplace name: {marketplace.get('name')}.")
    match = next((plugin for plugin in plugins if plugin.get("name") == "stella"), None)
    if match is None:
        return fail_result(name, "Claude marketplace does not contain the stella entry.")
    if match.get("source") != "./plugins/stella":
        return fail_result(name, "Claude marketplace does not expose stella from ./plugins/stella.")
    if match.get("agents") != "./plugins/stella/agents":
        return fail_result(name, "Claude marketplace does not point to the shared agents path.")
    return pass_result(name, "Claude marketplace metadata is present and points to the shared plugin root.")


def check_plugin_architecture() -> CheckResult:
    name = "plugin_architecture"
    missing: list[str] = []
    for relative in EXPECTED_AGENT_FILES:
        if not (REPO_PLUGIN / "agents" / relative).exists():
            missing.append(f"agents/{relative}")
    for relative in EXPECTED_SHARED_SKILLS:
        if not (REPO_PLUGIN / "skills" / relative).exists():
            missing.append(f"skills/{relative}")
    for skill_name, relative in EXPECTED_REFERENCE_FILES:
        if not (REPO_PLUGIN / "skills" / skill_name / relative).exists():
            missing.append(f"skills/{skill_name}/{relative}")
    if missing:
        return fail_result(name, f"Missing architecture files: {', '.join(missing)}.")
    return pass_result(name, "Agents, specialty workflow skills, and skill-local references are all present.")


def check_tradition_cli_split() -> CheckResult:
    name = "tradition_cli_split"
    texts = {
        "hellenistic": read_text(REPO_PLUGIN / "agents" / "hellenistic.md"),
        "modern": read_text(REPO_PLUGIN / "agents" / "modern.md"),
        "arabic": read_text(REPO_PLUGIN / "agents" / "arabic.md"),
    }
    needed = {
        "hellenistic": [
            "stella chart natal --house-system whole_sign",
            "stella chart synastry --house-system whole_sign",
        ],
        "modern": [
            "stella chart natal --house-system placidus",
            "stella chart synastry --house-system placidus",
        ],
        "arabic": [
            "stella chart natal --house-system whole_sign",
            "stella arabic lots",
        ],
    }
    missing: list[str] = []
    for agent_name, needles in needed.items():
        missing.extend([f"{agent_name}:{needle}" for needle in needles if needle not in texts[agent_name]])
    if missing:
        return fail_result(name, f"Tradition agents do not declare the expected CLI split: {', '.join(missing)}.")
    return pass_result(name, "Tradition agents make the natal/synastry CLI split explicit without duplicate skills.")


def check_plugin_readme_taxonomy() -> CheckResult:
    name = "plugin_readme_taxonomy"
    readme = read_text(REPO_PLUGIN / "README.md")
    needed = [
        "## Codex Skills",
        "## Required CLI",
        "## Agents",
        "## Skill References",
        "## Flow",
        "direct chart acquisition stays in the CLI",
    ]
    missing = [item for item in needed if item not in readme]
    if missing:
        return fail_result(name, f"Plugin README is missing: {', '.join(missing)}.")
    return pass_result(name, "Plugin README reflects the thinner skill surface, agent doctrine layer, and validation flow.")


def check_skill_contracts() -> CheckResult:
    name = "skill_contracts"
    checks = {
        REPO_PLUGIN / "skills" / "hellenistic" / "SKILL.md": [
            "required-cli:",
            "## Supporting CLI",
            "## Electional Workflow",
            "## Horary Workflow",
            "## Mundane Workflow",
            "question_understood_at",
            "## Boundary",
        ],
    }
    failures: list[str] = []
    for path, needles in checks.items():
        text = read_text(path)
        if any(needle not in text for needle in needles):
            failures.append(path.parent.name)
    validation = read_text(REPO_PLUGIN / "skills" / "validation" / "SKILL.md")
    if "## When to Use" not in validation or "stella validate claims" not in validation:
        failures.append("validation")
    if failures:
        return fail_result(name, f"Codex-facing workflow skills are missing the expected sections: {', '.join(failures)}.")
    return pass_result(name, "The remaining public skills are genuine multi-step workflows with clear validation boundaries.")


def check_removed_technique_skills() -> CheckResult:
    name = "removed_technique_skills"
    remaining = [str(path.parent.name) for path in REMOVED_TECHNIQUE_SKILLS if path.exists()]
    if remaining:
        return fail_result(name, f"Technique skills still exist as skill entrypoints: {', '.join(remaining)}.")
    return pass_result(name, "Technique-related skills were removed as first-class skill entrypoints.")


def check_removed_redundant_skills() -> CheckResult:
    name = "removed_redundant_skills"
    remaining = [str(path.parent.name) for path in REMOVED_REDUNDANT_SKILLS if path.exists()]
    if remaining:
        return fail_result(name, f"Redundant command-like or tradition-split skills still exist: {', '.join(remaining)}.")
    return pass_result(name, "Redundant command-like and tradition-split skills were removed from the main skill surface.")


def check_removed_legacy_directories() -> CheckResult:
    name = "removed_legacy_directories"
    remaining = [path.name for path in REMOVED_LEGACY_DIRECTORIES if path.exists()]
    if remaining:
        return fail_result(name, f"Legacy directories still clutter the plugin tree: {', '.join(remaining)}.")
    return pass_result(name, "Legacy split-skill, technique, and top-level doctrine directories were removed.")


def check_specialized_agents() -> CheckResult:
    name = "specialized_agents"
    hellenistic = read_text(REPO_PLUGIN / "agents" / "hellenistic.md")
    needed = [
        "## Electional Guidance",
        "## Horary Guidance",
        "## Mundane Guidance",
        "question_understood_at",
        "regional, jurisdiction-aware, and non-deterministic",
        "doctrine-first triage, not timestamp selection",
    ]
    missing = [item for item in needed if item not in hellenistic]
    if missing:
        return fail_result(name, f"Consolidated Hellenistic agent is missing: {', '.join(missing)}.")
    return pass_result(name, "The Hellenistic agent is consolidated and still carries natal/electional/horary/mundane guidance.")


def check_agent_technique_guidance() -> CheckResult:
    name = "agent_technique_guidance"
    agent_checks = {
        REPO_PLUGIN / "agents" / "hellenistic.md": [
            "## Required Flow",
            "## Natal Guidance",
            "## Synastry Guidance",
            "## Electional Guidance",
            "## Horary Guidance",
            "## Mundane Guidance",
        ],
        REPO_PLUGIN / "agents" / "modern.md": ["## Required Flow", "## Technique Emphasis"],
        REPO_PLUGIN / "agents" / "arabic.md": ["## Required Flow", "## Technique Emphasis", "## Lot Anchors"],
    }
    failures: list[str] = []
    for path, needles in agent_checks.items():
        text = read_text(path)
        if any(needle not in text for needle in needles):
            failures.append(path.stem)
        if "Use the `natal` skill" in text or "Use the `synastry` skill" in text:
            failures.append(f"{path.stem}-duplicate-cli-skill")
    validation = read_text(REPO_PLUGIN / "skills" / "validation" / "SKILL.md")
    if failures:
        return fail_result(name, f"Technique guidance is not yet embedded in all core agent docs: {', '.join(failures)}.")
    if "Codex may also install a Bash hook reminder" not in validation:
        return fail_result(name, "Validation skill does not document the additive Codex hook behavior.")
    return pass_result(name, "Technique guidance now lives in the agent docs, and agents no longer route natal/synastry through duplicate skills.")


def check_codex_hook_template() -> CheckResult:
    name = "codex_hook_template"
    template = load_json(REPO_CODEX_HOOK_TEMPLATE)
    hooks = template.get("hooks", {})
    for event_name in ("PreToolUse", "PostToolUse"):
        entries = hooks.get(event_name, [])
        if len(entries) != 1:
            return fail_result(name, f"{event_name} must contain exactly one Bash hook template entry.")
        entry = entries[0]
        if entry.get("matcher") != "Bash":
            return fail_result(name, f"{event_name} hook matcher is not Bash.")
        commands = entry.get("hooks", [])
        if len(commands) != 1 or commands[0].get("command") != "python3 __STELLA_HOOK_SCRIPT__":
            return fail_result(name, f"{event_name} hook command template is malformed.")
    script_text = read_text(REPO_CODEX_HOOK_SCRIPT)
    if "stella validate claims" not in script_text or "PreToolUse" not in script_text or "PostToolUse" not in script_text:
        return fail_result(name, "Codex hook script does not contain the expected validation reminder logic.")
    return pass_result(name, "Codex hook template and hook script are present and limited to Bash validation reminders.")


def check_help_surface() -> CheckResult:
    name = "help_surface"
    proc = run_command(["stella", "--help"])
    if proc.returncode != 0:
        return fail_result(name, proc.stderr.strip() or proc.stdout.strip())
    output = proc.stdout
    needed = ["chart", "timing", "arabic", "validate", "Agent usage patterns", "stella chart natal"]
    missing = [item for item in needed if item not in output]
    if missing:
        return fail_result(name, f"Root help is missing: {', '.join(missing)}.")
    return pass_result(name, "Root help exposes the grouped agent-first CLI surface.")


def check_natal_workflow() -> CheckResult:
    name = "natal_workflow"
    try:
        payload = run_json(["stella", "chart", "natal", *BIRTH_ARGS, "--house-system", "whole_sign", "--compact"])
    except Exception as exc:
        return fail_result(name, str(exc))
    house = payload["result"]["planets"]["sun"]["house"]
    if payload["type"] != "natal" or house != "Ninth_House":
        return fail_result(name, f"Unexpected natal payload: type={payload.get('type')} sun_house={house}.")
    return pass_result(name, "Whole-sign natal workflow executes and returns normalized output.")


def check_context_workflow() -> CheckResult:
    name = "context_workflow"
    try:
        payload = run_json(["stella", "chart", "context", *BIRTH_ARGS, "--compact"])
    except Exception as exc:
        return fail_result(name, str(exc))
    text = payload.get("result", {}).get("text", "")
    if payload.get("type") != "context" or "<stella_chart" not in text:
        return fail_result(name, "Context workflow did not return the expected STELLA-native agent block.")
    return pass_result(name, "Context workflow returns the STELLA-native agent block.")


def check_transits_workflow() -> CheckResult:
    name = "transits_workflow"
    try:
        payload = run_json(
            [
                "stella",
                "timing",
                "transits",
                *BIRTH_ARGS,
                "--transit-date",
                "2026-03-26",
                "--compact",
            ]
        )
    except Exception as exc:
        return fail_result(name, str(exc))
    if payload.get("type") != "transits":
        return fail_result(name, f"Unexpected transits payload type: {payload.get('type')}.")
    return pass_result(name, "Transit workflow executes and returns normalized output.")


def check_validation_workflow() -> CheckResult:
    name = "validation_workflow"
    try:
        chart_payload = run_json(["stella", "chart", "natal", *BIRTH_ARGS, "--house-system", "whole_sign", "--compact"])
        claims = [
            {"type": "ruler", "subject": "Aries", "value": "Mars"},
            {"type": "house", "subject": "Sun", "value": "Ninth_House"},
        ]
        bundle = json.dumps({"chart": chart_payload, "claims": claims})
        payload = run_json(["stella", "validate", "claims", "--stdin", "--compact"], input_text=bundle)
    except Exception as exc:
        return fail_result(name, str(exc))
    status = payload["result"]["summary"]["validation_status"]
    if status != "PASSED":
        return fail_result(name, f"Validation returned {status}.")
    return pass_result(name, "Validation-first workflow passes on structured natal claims.")


def check_synastry_workflow() -> CheckResult:
    name = "synastry_workflow"
    proc = run_command(["stella", "chart", "synastry", *BIRTH_ARGS, *PARTNER_ARGS, "--compact"])
    if proc.returncode != 0:
        output = proc.stderr.strip() or proc.stdout.strip()
        return fail_result(name, output)
    payload = json.loads(proc.stdout)
    if payload.get("type") != "synastry":
        return fail_result(name, f"Unexpected synastry payload type: {payload.get('type')}.")
    return pass_result(name, "Synastry workflow executes and returns normalized output.")


def check_codex_installed_sync() -> CheckResult:
    name = "codex_installed_sync"
    if not HOME_CODEX_PLUGIN.exists():
        return skip_result(name, f"Installed Codex plugin not found at {HOME_CODEX_PLUGIN}.")
    proc = diff_paths(REPO_PLUGIN, HOME_CODEX_PLUGIN)
    if proc.returncode != 0:
        detail = proc.stdout.strip() or proc.stderr.strip() or "Repo and installed Codex plugin differ."
        return fail_result(name, detail)
    return pass_result(name, "Installed Codex plugin matches the repo plugin.")


def check_codex_marketplace() -> CheckResult:
    name = "codex_marketplace"
    if not HOME_CODEX_MARKETPLACE.exists():
        return skip_result(name, f"Codex marketplace file not found at {HOME_CODEX_MARKETPLACE}.")
    data = load_json(HOME_CODEX_MARKETPLACE)
    names = {plugin["name"] for plugin in data.get("plugins", [])}
    if "stella" not in names:
        return fail_result(name, "Codex marketplace does not contain the stella plugin entry.")
    return pass_result(name, "Codex marketplace includes the stella plugin entry.")


def check_codex_hooks_install() -> CheckResult:
    name = "codex_hooks_install"
    if not HOME_CODEX_HOOKS.exists():
        return skip_result(name, f"Codex hooks file not found at {HOME_CODEX_HOOKS}.")
    data = load_json(HOME_CODEX_HOOKS)
    hooks = data.get("hooks", {})
    expected_command = f'python3 "{HOME_CODEX_PLUGIN / "hooks" / "validate_stella_bash.py"}"'
    for event_name in ("PreToolUse", "PostToolUse"):
        entries = hooks.get(event_name, [])
        if not any(
            entry.get("matcher") == "Bash"
            and any(hook.get("command") == expected_command for hook in entry.get("hooks", []))
            for entry in entries
        ):
            return fail_result(name, f"Codex hooks do not include the installed STELLA Bash reminder for {event_name}.")
    return pass_result(name, "Codex hooks include the installed STELLA Bash validation reminder.")


def check_claude_installed_sync() -> CheckResult:
    name = "claude_installed_sync"
    if not HOME_CLAUDE_PLUGIN.exists():
        return skip_result(name, f"Installed Claude plugin not found at {HOME_CLAUDE_PLUGIN}.")
    proc = diff_paths(REPO_PLUGIN, HOME_CLAUDE_PLUGIN)
    if proc.returncode != 0:
        detail = proc.stdout.strip() or proc.stderr.strip() or "Repo and installed Claude plugin differ."
        return fail_result(name, detail)
    if not HOME_CLAUDE_MARKETPLACE.exists():
        return fail_result(name, f"Installed Claude marketplace file not found at {HOME_CLAUDE_MARKETPLACE}.")
    repo_marketplace = load_json(REPO_CLAUDE_MARKETPLACE)
    home_marketplace = load_json(HOME_CLAUDE_MARKETPLACE)
    if repo_marketplace != home_marketplace:
        return fail_result(name, "Repo and installed Claude marketplace metadata differ.")
    return pass_result(name, "Installed Claude plugin and marketplace metadata match the repo.")


def check_claude_settings() -> CheckResult:
    name = "claude_settings"
    if not HOME_CLAUDE_SETTINGS.exists():
        return skip_result(name, f"Claude settings not found at {HOME_CLAUDE_SETTINGS}.")
    settings = load_json(HOME_CLAUDE_SETTINGS)
    enabled_plugins = settings.get("enabledPlugins", {})
    if enabled_plugins.get("stella@stella-marketplace") is not True:
        return fail_result(name, "Claude settings do not enable stella@stella-marketplace.")
    return pass_result(name, "Claude settings enable the STELLA plugin from the local marketplace.")


def run_checks(checks: list[Callable[[], CheckResult]]) -> list[CheckResult]:
    return [check() for check in checks]


def main() -> int:
    results = run_checks(
        [
            check_codex_manifest_assets,
            check_claude_manifest,
            check_claude_marketplace,
            check_plugin_architecture,
            check_tradition_cli_split,
            check_plugin_readme_taxonomy,
            check_skill_contracts,
            check_removed_technique_skills,
            check_removed_redundant_skills,
            check_removed_legacy_directories,
            check_specialized_agents,
            check_agent_technique_guidance,
            check_codex_hook_template,
            check_help_surface,
            check_natal_workflow,
            check_context_workflow,
            check_transits_workflow,
            check_validation_workflow,
            check_synastry_workflow,
            check_codex_installed_sync,
            check_codex_marketplace,
            check_codex_hooks_install,
            check_claude_installed_sync,
            check_claude_settings,
        ]
    )
    for result in results:
        print(f"[{result.status}] {result.name}: {result.detail}")

    failed = [result for result in results if result.status == "FAIL"]
    passed = [result for result in results if result.status == "PASS"]
    skipped = [result for result in results if result.status == "SKIP"]
    print()
    print(
        "Summary: "
        f"{len(passed)} passed, {len(failed)} failed, {len(skipped)} skipped, "
        f"{len(results)} total."
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
