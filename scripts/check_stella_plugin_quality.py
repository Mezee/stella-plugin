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

HOME_CODEX_PLUGIN = Path.home() / "plugins" / "stella"
HOME_CODEX_MARKETPLACE = Path.home() / ".agents" / "plugins" / "marketplace.json"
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
    required = {"name", "version", "description", "author", "homepage", "repository", "license", "keywords"}
    missing = sorted(required - manifest.keys())
    if missing:
        return fail_result(name, f"Claude manifest is missing fields: {', '.join(missing)}.")
    if manifest["name"] != "stella":
        return fail_result(name, f"Unexpected Claude manifest name: {manifest['name']}.")
    return pass_result(name, "Claude manifest parses and exposes the expected shared STELLA metadata.")


def check_claude_marketplace() -> CheckResult:
    name = "claude_marketplace"
    marketplace = load_json(REPO_CLAUDE_MARKETPLACE)
    plugins = marketplace.get("plugins", [])
    if marketplace.get("name") != "stella-marketplace":
        return fail_result(name, f"Unexpected Claude marketplace name: {marketplace.get('name')}.")
    if not any(plugin.get("name") == "stella" and plugin.get("source") == "./plugins/stella" for plugin in plugins):
        return fail_result(name, "Claude marketplace does not expose stella from ./plugins/stella.")
    return pass_result(name, "Claude marketplace metadata is present and points to the shared plugin root.")


def check_taxonomy_docs() -> CheckResult:
    name = "taxonomy_docs"
    readme = read_text(REPO_PLUGIN / "README.md")
    if "## Operational Skills" not in readme or "## Reference-Only Skills" not in readme:
        return fail_result(name, "Plugin README is missing the operational/reference-only split.")
    return pass_result(name, "Plugin README exposes operational and reference-only skill taxonomy.")


def check_reference_only_guardrails() -> CheckResult:
    name = "reference_only_guardrails"
    required = {
        "hellenistic-electional": "Do not produce computed judgments",
        "hellenistic-horary": "Do not produce computed horary judgments",
        "hellenistic-mundane": "Do not produce computed ingress, eclipse, or world-event judgments",
    }
    missing: list[str] = []
    for skill_dir, phrase in required.items():
        text = read_text(REPO_PLUGIN / "skills" / skill_dir / "SKILL.md")
        if "reference-only" not in text or phrase not in text:
            missing.append(skill_dir)
    if missing:
        return fail_result(name, f"Guardrail language missing or incomplete in: {', '.join(missing)}.")
    return pass_result(name, "Reference-only skills clearly block unsupported computed outputs.")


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
            check_taxonomy_docs,
            check_reference_only_guardrails,
            check_help_surface,
            check_natal_workflow,
            check_validation_workflow,
            check_synastry_workflow,
            check_codex_installed_sync,
            check_codex_marketplace,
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
