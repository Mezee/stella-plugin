from __future__ import annotations

import json

from typer.testing import CliRunner

from stella_cli.main import app

runner = CliRunner()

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


def invoke_json(args: list[str], input_text: str | None = None) -> dict:
    result = runner.invoke(app, args, input=input_text)
    assert result.exit_code == 0, result.output
    return json.loads(result.output)


def test_root_help_exposes_grouped_surface_and_agent_usage() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "chart" in result.output
    assert "timing" in result.output
    assert "vedic" in result.output
    assert "arabic" in result.output
    assert "validate" in result.output
    assert "Agent usage patterns" in result.output
    assert "stella chart natal" in result.output
    assert "stella validate claims" in result.output
    assert "daily-snapshot" not in result.output


def test_version_flag_is_available() -> None:
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "stella 0.1.0" in result.output


def test_chart_natal_help_includes_examples_and_birth_flags() -> None:
    result = runner.invoke(app, ["chart", "natal", "--help"])
    assert result.exit_code == 0
    assert "--name" in result.output
    assert "--date" in result.output
    assert "--time" in result.output
    assert "--house-system" in result.output
    assert "stella chart natal" in result.output
    assert "--stdin" in result.output


def test_grouped_natal_output_uses_normalized_envelope() -> None:
    payload = invoke_json(["chart", "natal", *BIRTH_ARGS, "--compact"])
    assert payload["status"] == "OK"
    assert payload["type"] == "natal"
    assert set(payload) == {"status", "type", "config", "input", "result", "metadata"}
    assert payload["input"]["birth_data"]["name"] == "Avery Example"
    assert "planets" in payload["result"]
    assert payload["metadata"]["backend"] == "kerykeion"


def test_context_output_uses_normalized_envelope_and_stella_text() -> None:
    payload = invoke_json(["chart", "context", *BIRTH_ARGS, "--compact"])
    assert payload["type"] == "context"
    assert isinstance(payload["result"]["text"], str)
    assert "<stella_chart" in payload["result"]["text"]
    assert 'timezone="America/New_York"' in payload["result"]["text"]
    assert "Greenwich" not in payload["result"]["text"]


def test_legacy_alias_matches_grouped_output() -> None:
    grouped = invoke_json(["chart", "natal", *BIRTH_ARGS, "--compact"])
    legacy = invoke_json(["natal", *BIRTH_ARGS, "--compact"])
    assert legacy == grouped


def test_stdin_json_input_works_for_context() -> None:
    input_payload = {
        "birth_data": {
            "name": "Toronto",
            "date": "2026-03-25",
            "time": "12:00",
            "latitude": 43.6532,
            "longitude": -79.3832,
            "timezone": "America/Toronto",
        }
    }
    payload = invoke_json(
        ["chart", "context", "--stdin", "--compact"],
        input_text=json.dumps(input_payload),
    )
    assert payload["type"] == "context"
    assert payload["input"]["birth_data"]["name"] == "Toronto"
    assert 'timezone="America/Toronto"' in payload["result"]["text"]


def test_invalid_stdin_schema_fails_fast_with_actionable_error() -> None:
    result = runner.invoke(app, ["chart", "natal", "--stdin", "--compact"], input='["bad"]')
    assert result.exit_code == 2
    assert "JSON object" in result.output


def test_arabic_lots_output_is_structured() -> None:
    payload = invoke_json(["arabic", "lots", *BIRTH_ARGS, "--compact"])
    assert payload["type"] == "arabic_lots"
    assert "lots" in payload["result"]


def test_synastry_output_is_structured() -> None:
    payload = invoke_json(["chart", "synastry", *BIRTH_ARGS, *PARTNER_ARGS, "--compact"])
    assert payload["type"] == "synastry"
    assert payload["input"]["comparison_birth_data"]["name"] == "Jordan Example"
    assert "relationship_score" in payload["result"]["synastry"]


def test_nakshatras_output_contains_janma_nakshatra() -> None:
    payload = invoke_json(["vedic", "nakshatras", *BIRTH_ARGS, "--compact"])
    assert payload["type"] == "nakshatras"
    assert "janma_nakshatra" in payload["result"]


def test_dasas_output_contains_current_periods() -> None:
    payload = invoke_json(
        ["timing", "dasas", *BIRTH_ARGS, "--reference-date", "2026-03-25", "--compact"]
    )
    assert payload["type"] == "dasas"
    assert "current_periods" in payload["result"]


def test_validate_claims_supports_stdin_bundle(tmp_path) -> None:
    chart_payload = invoke_json(["chart", "natal", *BIRTH_ARGS, "--compact"])
    bundle = {
        "chart": chart_payload,
        "claims": [{"type": "ruler", "subject": "Aries", "value": "Mars"}],
    }
    payload = invoke_json(
        ["validate", "claims", "--stdin", "--compact"],
        input_text=json.dumps(bundle),
    )
    assert payload["type"] == "validate"
    assert payload["result"]["summary"]["validation_status"] == "PASSED"


def test_validate_claims_supports_chart_file_plus_stdin_claims(tmp_path) -> None:
    chart_file = tmp_path / "chart.json"
    chart_payload = invoke_json(["chart", "natal", *BIRTH_ARGS, "--compact"])
    chart_file.write_text(json.dumps(chart_payload))
    claims = [{"type": "ruler", "subject": "Aries", "value": "Mars"}]
    payload = invoke_json(
        ["validate", "claims", "--chart-file", str(chart_file), "--stdin", "--compact"],
        input_text=json.dumps(claims),
    )
    assert payload["result"]["summary"]["validation_status"] == "PASSED"


def test_validate_root_alias_supports_previous_surface(tmp_path) -> None:
    chart_file = tmp_path / "chart.json"
    claims_file = tmp_path / "claims.json"
    chart_payload = invoke_json(["chart", "natal", *BIRTH_ARGS, "--compact"])
    chart_file.write_text(json.dumps(chart_payload))
    claims_file.write_text(json.dumps([{"type": "ruler", "subject": "Aries", "value": "Mars"}]))
    payload = invoke_json(
        ["validate", "--chart-file", str(chart_file), "--claims-file", str(claims_file), "--compact"]
    )
    assert payload["type"] == "validate"
    assert payload["result"]["summary"]["validation_status"] == "PASSED"
