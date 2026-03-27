from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from typing import Annotated, Any, Optional

import typer
from kerykeion import AstrologicalSubjectFactory
from kerykeion.chart_data_factory import ChartDataFactory
from kerykeion.planetary_return_factory import PlanetaryReturnFactory

from stella_cli.arabic import compute_arabic_lots
from stella_cli.validation import load_json_file, validate_claims
from stella_cli.vedic import compute_dasa_payload, compute_nakshatra_payload
from tools.kerykeion_adapter import ORB_POLICIES, BirthData, ChartSettings, KerykeionAdapter
from tools.scripts.transit_calculator import calculate_transits

STELLA_VERSION = "0.1.0"

ROOT_HELP = """STELLA agent-first astrology CLI.

Agent usage patterns:
- Prefer grouped commands such as `stella chart natal` and `stella timing transits`.
- Every data-ingesting command accepts flags, `--input FILE`, or `--stdin`.
- When piping JSON, use `--compact` for machine-to-machine workflows.
- Legacy top-level commands like `stella natal` still work as hidden aliases.

Examples:
  stella chart natal --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
  cat birth.json | stella chart context --stdin --compact
  cat bundle.json | stella validate claims --stdin --compact
"""

app = typer.Typer(add_completion=True, no_args_is_help=True, help=ROOT_HELP)
chart_app = typer.Typer(no_args_is_help=True, help="Chart calculations with examples in each subcommand.")
timing_app = typer.Typer(no_args_is_help=True, help="Timing and predictive calculations.")
vedic_app = typer.Typer(no_args_is_help=True, help="Vedic analysis commands.")
arabic_app = typer.Typer(no_args_is_help=True, help="Arabic and medieval derived-point commands.")
validate_app = typer.Typer(no_args_is_help=True, invoke_without_command=True, help="Structured validation commands.")

app.add_typer(chart_app, name="chart")
app.add_typer(timing_app, name="timing")
app.add_typer(vedic_app, name="vedic")
app.add_typer(arabic_app, name="arabic")
app.add_typer(validate_app, name="validate")

InputFileOption = Annotated[
    Optional[Path],
    typer.Option(
        "--input",
        exists=True,
        dir_okay=False,
        readable=True,
        resolve_path=True,
        help="Read command JSON input from a file.",
    ),
]
UseStdinOption = Annotated[
    bool,
    typer.Option(
        "--stdin",
        help="Read command JSON input from stdin.",
    ),
]
CompactOption = Annotated[
    bool,
    typer.Option(
        "--compact",
        help="Emit compact JSON instead of pretty JSON.",
    ),
]

MaybeNameOption = Annotated[Optional[str], typer.Option("--name", help="Person name")]
MaybeDateOption = Annotated[Optional[str], typer.Option("--date", help="Birth date in YYYY-MM-DD")]
MaybeTimeOption = Annotated[Optional[str], typer.Option("--time", help="Birth time in HH:MM")]
MaybeLatOption = Annotated[Optional[float], typer.Option("--lat", help="Latitude")]
MaybeLngOption = Annotated[Optional[float], typer.Option("--lng", help="Longitude")]
MaybeTimezoneOption = Annotated[Optional[str], typer.Option("--tz", help="IANA timezone string")]
HouseSystemOption = Annotated[str, typer.Option("--house-system", help="House system", show_default=True)]
ZodiacFrameworkOption = Annotated[
    str,
    typer.Option("--zodiac-framework", help="Zodiac framework", show_default=True, case_sensitive=False),
]
OrbPolicyOption = Annotated[
    str,
    typer.Option("--orb-policy", help="Aspect orb policy", show_default=True, case_sensitive=False),
]
TimezoneStrategyOption = Annotated[
    str,
    typer.Option("--timezone-strategy", help="Timezone strategy label", show_default=True),
]


def version_callback(value: bool) -> None:
    if value:
        typer.echo(f"stella {STELLA_VERSION}")
        raise typer.Exit()


@app.callback()
def main_callback(
    version: Annotated[
        Optional[bool],
        typer.Option("--version", callback=version_callback, is_eager=True, help="Show version and exit"),
    ] = None,
) -> None:
    """Structured astrology calculations with installable shell completion support."""


def make_args(**kwargs: Any) -> SimpleNamespace:
    return SimpleNamespace(**kwargs)


def fail_usage(message: str, example: Optional[str] = None) -> None:
    if example:
        message = f"{message}\nExample:\n  {example}"
    typer.secho(message, fg=typer.colors.RED, err=True)
    raise typer.Exit(2)


def load_json_source(use_stdin: bool, input_file: Optional[Path]) -> dict[str, Any]:
    if use_stdin and input_file:
        fail_usage("Use either --stdin or --input, not both.")
    if input_file:
        return json.loads(input_file.read_text())
    if use_stdin:
        raw = sys.stdin.read()
        if not raw.strip():
            fail_usage("--stdin was provided but stdin was empty.")
        try:
            loaded = json.loads(raw)
        except json.JSONDecodeError as exc:
            fail_usage(f"Invalid JSON from stdin: {exc}")
        if not isinstance(loaded, dict):
            fail_usage("Command stdin input must be a JSON object.")
        return loaded
    return {}


def today_iso() -> str:
    return datetime.now().date().isoformat()


def validate_choice(value: str, allowed: set[str], option_name: str) -> str:
    normalized = value.lower().strip()
    if normalized not in allowed:
        allowed_text = ", ".join(sorted(allowed))
        fail_usage(f"Unsupported {option_name}: {value}. Expected one of: {allowed_text}.")
    return normalized


def merge_value(flag_value: Any, payload: dict[str, Any], *keys: str) -> Any:
    if flag_value is not None:
        return flag_value
    for key in keys:
        if key in payload and payload[key] is not None:
            return payload[key]
    return None


def normalize_birth_data(payload: dict[str, Any]) -> dict[str, Any]:
    birth = payload.get("birth_data", {})
    return {
        "name": birth.get("name", payload.get("name")),
        "date": birth.get("date", payload.get("date")),
        "time": birth.get("time", payload.get("time")),
        "lat": birth.get("latitude", payload.get("lat")),
        "lng": birth.get("longitude", payload.get("lng")),
        "tz": birth.get("timezone", payload.get("tz")),
    }


def resolve_common_args(
    *,
    command_name: str,
    use_stdin: bool,
    input_file: Optional[Path],
    name: Optional[str],
    date: Optional[str],
    time: Optional[str],
    lat: Optional[float],
    lng: Optional[float],
    tz: Optional[str],
    house_system: str,
    zodiac_framework: str,
    orb_policy: str,
    timezone_strategy: str,
    example: str,
) -> tuple[SimpleNamespace, dict[str, Any]]:
    payload = load_json_source(use_stdin, input_file)
    birth = normalize_birth_data(payload)
    resolved = {
        "name": merge_value(name, birth, "name"),
        "date": merge_value(date, birth, "date"),
        "time": merge_value(time, birth, "time"),
        "lat": merge_value(lat, birth, "lat"),
        "lng": merge_value(lng, birth, "lng"),
        "tz": merge_value(tz, birth, "tz"),
    }
    missing = [f"--{key}" for key, value in resolved.items() if value is None]
    if missing:
        fail_usage(f"{command_name} is missing required inputs: {', '.join(missing)}.", example)
    return (
        make_args(
            name=resolved["name"],
            date=resolved["date"],
            time=resolved["time"],
            lat=resolved["lat"],
            lng=resolved["lng"],
            tz=resolved["tz"],
            house_system=house_system,
            zodiac_framework=validate_choice(zodiac_framework, {"tropical", "sidereal"}, "zodiac framework"),
            orb_policy=validate_choice(orb_policy, set(ORB_POLICIES), "orb policy"),
            timezone_strategy=timezone_strategy,
        ),
        payload,
    )


def build_settings(args: Any) -> ChartSettings:
    return ChartSettings(
        house_system=args.house_system,
        zodiac_framework=args.zodiac_framework,
        orb_policy=args.orb_policy,
        timezone_strategy=args.timezone_strategy,
        online=False,
    )


def build_birth(args: Any) -> BirthData:
    return BirthData(
        name=args.name,
        date=args.date,
        time=args.time,
        lat=args.lat,
        lng=args.lng,
        tz_str=args.tz,
    )


def build_adapter(args: Any) -> KerykeionAdapter:
    return KerykeionAdapter(settings=build_settings(args))


def create_subject(args: Any) -> Any:
    return build_adapter(args).create_subject(build_birth(args))


def clone_args(args: Any, **updates: Any) -> SimpleNamespace:
    values = vars(args).copy()
    values.update(updates)
    return make_args(**values)


def create_direct_subject(
    *,
    name: str,
    date: str,
    time: str,
    lng: float,
    lat: float,
    tz: str,
) -> Any:
    return AstrologicalSubjectFactory.from_birth_data(
        name=name,
        year=int(date.split("-")[0]),
        month=int(date.split("-")[1]),
        day=int(date.split("-")[2]),
        hour=int(time.split(":")[0]),
        minute=int(time.split(":")[1]),
        lng=lng,
        lat=lat,
        tz_str=tz,
        online=False,
    )


def get_planet_data(planet: Any) -> dict[str, Any]:
    if isinstance(planet, dict):
        source = planet
        return {
            "name": source.get("name", ""),
            "sign": source.get("sign", ""),
            "sign_num": source.get("sign_num", 0),
            "position": round(source.get("position", 0.0), 2),
            "abs_pos": round(source.get("abs_pos", 0.0), 2),
            "house": source.get("house", ""),
            "retrograde": source.get("retrograde", False),
            "element": source.get("element", ""),
            "quality": source.get("quality", ""),
        }
    return {
        "name": getattr(planet, "name", ""),
        "sign": getattr(planet, "sign", ""),
        "sign_num": getattr(planet, "sign_num", 0),
        "position": round(getattr(planet, "position", 0.0), 2),
        "abs_pos": round(getattr(planet, "abs_pos", 0.0), 2),
        "house": getattr(planet, "house", ""),
        "retrograde": getattr(planet, "retrograde", False),
        "element": getattr(planet, "element", ""),
        "quality": getattr(planet, "quality", ""),
    }


def format_json(payload: Any, compact: bool) -> str:
    if compact:
        return json.dumps(payload, separators=(",", ":"))
    return json.dumps(payload, indent=2)


def emit_json(payload: Any, compact: bool) -> None:
    typer.echo(format_json(payload, compact))


def build_config(args: Any) -> dict[str, Any]:
    return {
        "house_system": args.house_system,
        "zodiac_framework": args.zodiac_framework,
        "orb_policy": args.orb_policy,
        "timezone_strategy": args.timezone_strategy,
        "online": False,
    }


def build_birth_input(args: Any) -> dict[str, Any]:
    return {
        "name": args.name,
        "date": args.date,
        "time": args.time,
        "latitude": args.lat,
        "longitude": args.lng,
        "timezone": args.tz,
    }


def normalize_payload(
    *,
    command: str,
    args: Any,
    result: dict[str, Any],
    backend: str,
    extra_input: Optional[dict[str, Any]] = None,
    extra_metadata: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    payload = {
        "status": "OK",
        "type": command,
        "config": build_config(args),
        "input": {"birth_data": build_birth_input(args)},
        "result": result,
        "metadata": {"backend": backend, "command": command, "cli_version": STELLA_VERSION},
    }
    if extra_input:
        payload["input"].update(extra_input)
    if extra_metadata:
        payload["metadata"].update(extra_metadata)
    return payload


def extract_chart_result(chart: dict[str, Any]) -> dict[str, Any]:
    return {
        "name": chart["name"],
        "planets": chart["planets"],
        "houses": chart["houses"],
        "asc": chart["asc"],
        "mc": chart["mc"],
        "aspects": chart["aspects"],
    }


def emit_payload(payload: dict[str, Any], compact: bool) -> None:
    emit_json(payload, compact)


def natal_payload(args: Any) -> dict[str, Any]:
    chart = build_adapter(args).natal_chart(build_birth(args))
    return normalize_payload(
        command="natal",
        args=args,
        backend="kerykeion",
        result=extract_chart_result(chart),
    )


def snapshot_payload(args: Any) -> dict[str, Any]:
    chart = build_adapter(args).snapshot_chart(build_birth(args))
    return normalize_payload(
        command="daily_snapshot",
        args=args,
        backend="kerykeion",
        result=extract_chart_result(chart),
        extra_metadata={"snapshot_type": "sky_snapshot"},
    )


def build_context_text(args: Any) -> str:
    chart = build_adapter(args).natal_chart(build_birth(args))
    planets = chart["planets"]
    houses = chart["houses"]
    aspect_lines = [
        f'    <aspect between="{aspect["planet_a"]}|{aspect["planet_b"]}" type="{aspect["aspect"]}" orb="{aspect["orb"]:.2f}" distance="{aspect["distance"]:.2f}" />'
        for aspect in chart["aspects"]
    ] or ['    <aspect none="true" />']
    planet_lines = [
        f'    <point id="{key}" name="{data["name"]}" sign="{data["sign"]}" degree="{data["position"]:.2f}" abs_pos="{data["abs_pos"]:.2f}" house="{data["house"]}" retrograde="{str(data["retrograde"]).lower()}" element="{data["element"]}" quality="{data["quality"]}" />'
        for key, data in planets.items()
        if isinstance(data, dict) and "name" in data
    ]
    house_lines = [
        f'    <house id="{key}" name="{data["name"]}" sign="{data["sign"]}" cusp_degree="{data["position"]:.2f}" abs_pos="{data["abs_pos"]:.2f}" />'
        for key, data in houses.items()
    ]
    return "\n".join(
        [
            f'<stella_chart name="{args.name}" chart_type="agent_context">',
            "  <source engine=\"stella\" backend=\"kerykeion\" />",
            f'  <input date="{args.date}" time="{args.time}" latitude="{args.lat}" longitude="{args.lng}" timezone="{args.tz}" />',
            f'  <config zodiac_framework="{args.zodiac_framework}" house_system="{args.house_system}" orb_policy="{args.orb_policy}" timezone_strategy="{args.timezone_strategy}" />',
            f'  <angles asc="{chart["asc"]}" mc="{chart["mc"]}" />',
            "  <planets>",
            *planet_lines,
            "  </planets>",
            "  <houses>",
            *house_lines,
            "  </houses>",
            "  <aspects>",
            *aspect_lines,
            "  </aspects>",
            "  <agent_notes>",
            "    <note>Interpret coordinates and timezone as canonical input.</note>",
            "    <note>Do not infer city names unless provided separately by the caller.</note>",
            "    <note>Use result.planets, result.houses, and result.aspects as the primary reasoning substrate.</note>",
            "  </agent_notes>",
            "</stella_chart>",
        ]
    )

def solar_return_payload(args: Any) -> dict[str, Any]:
    subject = create_subject(args)
    sr_lat = args.sr_lat if args.sr_lat is not None else args.lat
    sr_lng = args.sr_lng if args.sr_lng is not None else args.lng
    sr_tz = args.sr_tz if args.sr_tz is not None else args.tz
    return_factory = PlanetaryReturnFactory(subject, lng=sr_lng, lat=sr_lat, tz_str=sr_tz, online=False)
    _, month, day = (int(part) for part in args.date.split("-"))
    solar_return = return_factory.next_return_from_date(args.year, month, day, return_type="Solar")
    return normalize_payload(
        command="solar_return",
        args=args,
        backend="kerykeion",
        extra_input={"return_location": {"latitude": sr_lat, "longitude": sr_lng, "timezone": sr_tz}, "year": args.year},
        result={
            "name": args.name,
            "solar_return_date": solar_return.iso_formatted_local_datetime.split("T")[0],
            "angles": {
                "asc": {"sign": solar_return.first_house.sign, "degree": round(solar_return.first_house.position, 2)},
                "mc": {"sign": solar_return.tenth_house.sign, "degree": round(solar_return.tenth_house.position, 2)},
                "desc": {"sign": solar_return.seventh_house.sign, "degree": round(solar_return.seventh_house.position, 2)},
                "ic": {"sign": solar_return.fourth_house.sign, "degree": round(solar_return.fourth_house.position, 2)},
            },
            "planets": {
                "sun": get_planet_data(solar_return.sun),
                "moon": get_planet_data(solar_return.moon),
                "mercury": get_planet_data(solar_return.mercury),
                "venus": get_planet_data(solar_return.venus),
                "mars": get_planet_data(solar_return.mars),
                "jupiter": get_planet_data(solar_return.jupiter),
                "saturn": get_planet_data(solar_return.saturn),
                "uranus": get_planet_data(solar_return.uranus),
                "neptune": get_planet_data(solar_return.neptune),
                "pluto": get_planet_data(solar_return.pluto),
            },
        },
    )


def lunar_return_payload(args: Any) -> dict[str, Any]:
    subject = create_subject(args)
    target = datetime.strptime(args.target_date, "%Y-%m-%d")
    return_factory = PlanetaryReturnFactory(subject, lng=args.lng, lat=args.lat, tz_str=args.tz, online=False)
    lunar_return = return_factory.next_return_from_date(target.year, target.month, target.day, return_type="Lunar")
    return normalize_payload(
        command="lunar_return",
        args=args,
        backend="kerykeion",
        extra_input={"target_date": args.target_date},
        result={
            "name": args.name,
            "lunar_return_date": lunar_return.iso_formatted_local_datetime.split("T")[0],
            "angles": {
                "asc": {"sign": lunar_return.first_house.sign, "degree": round(lunar_return.first_house.position, 2)},
                "mc": {"sign": lunar_return.tenth_house.sign, "degree": round(lunar_return.tenth_house.position, 2)},
            },
            "planets": {
                "moon": get_planet_data(lunar_return.moon),
                "sun": get_planet_data(lunar_return.sun),
                "mercury": get_planet_data(lunar_return.mercury),
                "venus": get_planet_data(lunar_return.venus),
                "mars": get_planet_data(lunar_return.mars),
            },
        },
    )


def synastry_payload(args: Any) -> dict[str, Any]:
    person_one = create_direct_subject(name=args.name, date=args.date, time=args.time, lng=args.lng, lat=args.lat, tz=args.tz)
    person_two = create_direct_subject(name=args.name2, date=args.date2, time=args.time2, lng=args.lng2, lat=args.lat2, tz=args.tz2)
    data = ChartDataFactory.create_synastry_chart_data(person_one, person_two)
    return normalize_payload(
        command="synastry",
        args=args,
        backend="kerykeion",
        extra_input={"comparison_birth_data": {"name": args.name2, "date": args.date2, "time": args.time2, "latitude": args.lat2, "longitude": args.lng2, "timezone": args.tz2}},
        result={
            "person1": {"name": args.name, "sun": get_planet_data(person_one.sun), "moon": get_planet_data(person_one.moon), "venus": get_planet_data(person_one.venus), "mars": get_planet_data(person_one.mars), "asc": person_one.first_house.sign},
            "person2": {"name": args.name2, "sun": get_planet_data(person_two.sun), "moon": get_planet_data(person_two.moon), "venus": get_planet_data(person_two.venus), "mars": get_planet_data(person_two.mars), "asc": person_two.first_house.sign},
            "synastry": data.model_dump() if hasattr(data, "model_dump") else data,
        },
    )


def transits_payload(args: Any) -> dict[str, Any]:
    natal_subject = create_direct_subject(name=args.name, date=args.date, time=args.time, lng=args.lng, lat=args.lat, tz=args.tz)
    natal_subject.lng = args.lng
    natal_subject.lat = args.lat
    natal_subject.tz_str = args.tz
    transit_result = calculate_transits(natal_subject, args.transit_date)
    return normalize_payload(
        command="transits",
        args=args,
        backend="kerykeion+swisseph_style_logic",
        extra_input={"transit_date": args.transit_date},
        result={
            "transit_date": transit_result["transit_date"],
            "transit_positions": transit_result["transit_positions"],
            "war_aspects": transit_result["war_aspects"],
            "summary": transit_result["summary"],
            "natal_chart": {
                "name": args.name,
                "sun": {"sign": natal_subject.sun.sign, "degree": round(natal_subject.sun.position, 2)},
                "moon": {"sign": natal_subject.moon.sign, "degree": round(natal_subject.moon.position, 2)},
                "mars": {"sign": natal_subject.mars.sign, "degree": round(natal_subject.mars.position, 2)},
                "asc": natal_subject.first_house.sign,
                "mc": natal_subject.tenth_house.sign,
            },
        },
    )


def nakshatra_payload(args: Any) -> dict[str, Any]:
    source_args = clone_args(args, zodiac_framework="tropical")
    chart = build_adapter(source_args).natal_chart(build_birth(source_args))
    return normalize_payload(
        command="nakshatras",
        args=args,
        backend="kerykeion+swisseph",
        result=compute_nakshatra_payload(chart, args.date, args.time, args.tz),
    )


def dasa_payload(args: Any, reference_date: str) -> dict[str, Any]:
    source_args = clone_args(args, zodiac_framework="tropical")
    chart = build_adapter(source_args).natal_chart(build_birth(source_args))
    return normalize_payload(
        command="dasas",
        args=args,
        backend="kerykeion+swisseph",
        extra_input={"reference_date": reference_date},
        result=compute_dasa_payload(chart, args.date, args.time, args.tz, reference_date),
    )


def arabic_lots_payload(args: Any, lots_csv: str) -> dict[str, Any]:
    requested_lots = [item.strip().lower() for item in lots_csv.split(",") if item.strip()]
    return normalize_payload(
        command="arabic_lots",
        args=args,
        backend="kerykeion",
        extra_input={"lots": requested_lots},
        result={"lots": compute_arabic_lots(build_birth(args), build_settings(args), requested_lots)},
    )


def resolve_validate_input(
    *,
    chart_file: Optional[Path],
    claims_file: Optional[Path],
    use_stdin: bool,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    chart_payload = load_json_file(str(chart_file)) if chart_file else None
    claims_payload = load_json_file(str(claims_file)) if claims_file else None
    stdin_payload: Any = None
    if use_stdin:
        raw = sys.stdin.read()
        if not raw.strip():
            fail_usage("--stdin was provided but stdin was empty.")
        try:
            stdin_payload = json.loads(raw)
        except json.JSONDecodeError as exc:
            fail_usage(f"Invalid JSON from stdin: {exc}")

    if use_stdin and chart_payload is None and claims_payload is None:
        if not isinstance(stdin_payload, dict) or "chart" not in stdin_payload or "claims" not in stdin_payload:
            fail_usage("When validate claims uses only --stdin, stdin must be a JSON object with `chart` and `claims`.")
        chart_payload = stdin_payload["chart"]
        claims_payload = stdin_payload["claims"]
    elif use_stdin and chart_payload is not None and claims_payload is None:
        if not isinstance(stdin_payload, list):
            fail_usage("When --chart-file is provided with --stdin, stdin must be a JSON array of claims.")
        claims_payload = stdin_payload
    elif use_stdin and chart_payload is None and claims_payload is not None:
        if not isinstance(stdin_payload, dict):
            fail_usage("When --claims-file is provided with --stdin, stdin must be a chart payload JSON object.")
        chart_payload = stdin_payload

    if chart_payload is None or claims_payload is None:
        fail_usage(
            "validate claims requires a chart payload and a claims array.",
            "stella validate claims --chart-file chart.json --claims-file claims.json",
        )
    if not isinstance(claims_payload, list):
        fail_usage("Claims input must be a JSON array.")
    return chart_payload, claims_payload


def emit_validation_payload(chart_source: str, claims_source: str, chart_payload: dict[str, Any], claims: list[dict[str, Any]], compact: bool) -> None:
    emit_json(
        {
            "status": "OK",
            "type": "validate",
            "config": {},
            "input": {"chart_source": chart_source, "claims_source": claims_source},
            "result": validate_claims(chart_payload, claims),
            "metadata": {"backend": "stella", "command": "validate", "cli_version": STELLA_VERSION},
        },
        compact,
    )


@chart_app.command("natal")
def chart_natal(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Generate a natal chart payload.

    Examples:
      stella chart natal --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
      cat birth.json | stella chart natal --stdin --compact
    """
    args, _ = resolve_common_args(
        command_name="chart natal",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella chart natal --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York',
    )
    emit_payload(natal_payload(args), compact)


@chart_app.command("context")
def chart_context(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Generate an AI-ready chart context block.

    Examples:
      stella chart context --name Toronto --date 2026-03-25 --time 12:00 --lat 43.6532 --lng -79.3832 --tz America/Toronto --compact
      cat birth.json | stella chart context --stdin --compact
    """
    args, _ = resolve_common_args(
        command_name="chart context",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example="cat birth.json | stella chart context --stdin --compact",
    )
    emit_payload(
        normalize_payload(command="context", args=args, backend="kerykeion", result={"text": build_context_text(args)}),
        compact,
    )


@chart_app.command("snapshot")
def chart_snapshot(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Generate a normalized sky snapshot.

    Examples:
      stella chart snapshot --name Toronto --date 2026-03-26 --time 12:00 --lat 43.6532 --lng -79.3832 --tz America/Toronto --compact
      cat birth.json | stella chart snapshot --stdin --compact
    """
    args, _ = resolve_common_args(
        command_name="chart snapshot",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example="stella chart snapshot --name Toronto --date 2026-03-26 --time 12:00 --lat 43.6532 --lng -79.3832 --tz America/Toronto",
    )
    emit_payload(snapshot_payload(args), compact)


@chart_app.command("solar-return")
def chart_solar_return(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    year: Annotated[Optional[int], typer.Option("--year", help="Solar return year")] = None,
    sr_lat: Annotated[Optional[float], typer.Option("--sr-lat", help="Return latitude override")] = None,
    sr_lng: Annotated[Optional[float], typer.Option("--sr-lng", help="Return longitude override")] = None,
    sr_tz: Annotated[Optional[str], typer.Option("--sr-tz", help="Return timezone override")] = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Calculate a solar return.

    Examples:
      stella chart solar-return --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --year 2026 --compact
      cat solar_return.json | stella chart solar-return --stdin --compact
    """
    args, payload = resolve_common_args(
        command_name="chart solar-return",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella chart solar-return --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --year 2026',
    )
    return_location = payload.get("return_location", {})
    args.year = year if year is not None else payload.get("year")
    args.sr_lat = sr_lat if sr_lat is not None else return_location.get("latitude")
    args.sr_lng = sr_lng if sr_lng is not None else return_location.get("longitude")
    args.sr_tz = sr_tz if sr_tz is not None else return_location.get("timezone")
    if args.year is None:
        fail_usage("chart solar-return requires --year.", 'stella chart solar-return --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --year 2026')
    emit_payload(solar_return_payload(args), compact)


@chart_app.command("lunar-return")
def chart_lunar_return(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    target_date: Annotated[Optional[str], typer.Option("--target-date", help="Target date in YYYY-MM-DD")] = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Calculate a lunar return.

    Examples:
      stella chart lunar-return --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --target-date 2026-03-26 --compact
      cat lunar_return.json | stella chart lunar-return --stdin --compact
    """
    args, payload = resolve_common_args(
        command_name="chart lunar-return",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella chart lunar-return --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --target-date 2026-03-26',
    )
    args.target_date = target_date if target_date is not None else payload.get("target_date")
    if args.target_date is None:
        fail_usage("chart lunar-return requires --target-date.", 'stella chart lunar-return --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --target-date 2026-03-26')
    emit_payload(lunar_return_payload(args), compact)


@chart_app.command("synastry")
def chart_synastry(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    name2: Annotated[Optional[str], typer.Option("--name2", help="Second person name")] = None,
    date2: Annotated[Optional[str], typer.Option("--date2", help="Second birth date in YYYY-MM-DD")] = None,
    time2: Annotated[Optional[str], typer.Option("--time2", help="Second birth time in HH:MM")] = None,
    lat2: Annotated[Optional[float], typer.Option("--lat2", help="Second latitude")] = None,
    lng2: Annotated[Optional[float], typer.Option("--lng2", help="Second longitude")] = None,
    tz2: Annotated[Optional[str], typer.Option("--tz2", help="Second timezone")] = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Calculate synastry for two charts.

    Examples:
      stella chart synastry --name A --date 1990-01-01 --time 12:00 --lat 40 --lng -74 --tz America/New_York --name2 B --date2 1992-02-02 --time2 13:00 --lat2 34 --lng2 -118 --tz2 America/Los_Angeles --compact
      cat synastry_input.json | stella chart synastry --stdin --compact
    """
    args, payload = resolve_common_args(
        command_name="chart synastry",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example="stella chart synastry --name A --date 1990-01-01 --time 12:00 --lat 40 --lng -74 --tz America/New_York --name2 B --date2 1992-02-02 --time2 13:00 --lat2 34 --lng2 -118 --tz2 America/Los_Angeles",
    )
    comparison = payload.get("comparison_birth_data", {})
    args.name2 = name2 if name2 is not None else comparison.get("name")
    args.date2 = date2 if date2 is not None else comparison.get("date")
    args.time2 = time2 if time2 is not None else comparison.get("time")
    args.lat2 = lat2 if lat2 is not None else comparison.get("latitude")
    args.lng2 = lng2 if lng2 is not None else comparison.get("longitude")
    args.tz2 = tz2 if tz2 is not None else comparison.get("timezone")
    missing = [flag for flag, value in {"--name2": args.name2, "--date2": args.date2, "--time2": args.time2, "--lat2": args.lat2, "--lng2": args.lng2, "--tz2": args.tz2}.items() if value is None]
    if missing:
        fail_usage(f"chart synastry is missing required comparison inputs: {', '.join(missing)}.")
    emit_payload(synastry_payload(args), compact)


@timing_app.command("transits")
def timing_transits(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    transit_date: Annotated[Optional[str], typer.Option("--transit-date", help="Transit date in YYYY-MM-DD")] = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Calculate transits to a natal chart.

    Examples:
      stella timing transits --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --transit-date 2026-03-26 --compact
      cat transits_input.json | stella timing transits --stdin --compact
    """
    args, payload = resolve_common_args(
        command_name="timing transits",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella timing transits --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --transit-date 2026-03-26',
    )
    args.transit_date = transit_date if transit_date is not None else payload.get("transit_date")
    if args.transit_date is None:
        fail_usage("timing transits requires --transit-date.")
    emit_payload(transits_payload(args), compact)


@timing_app.command("dasas")
def timing_dasas(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    reference_date: Annotated[Optional[str], typer.Option("--reference-date", help="Reference date in YYYY-MM-DD")] = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "whole_sign",
    zodiac_framework: ZodiacFrameworkOption = "sidereal",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Calculate Vimshottari dasha periods.

    Examples:
      stella timing dasas --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --reference-date 2026-03-26 --compact
      cat dasa_input.json | stella timing dasas --stdin --compact
    """
    args, payload = resolve_common_args(
        command_name="timing dasas",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella timing dasas --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --reference-date 2026-03-26',
    )
    resolved_reference_date = reference_date if reference_date is not None else payload.get("reference_date") or today_iso()
    emit_payload(dasa_payload(args, resolved_reference_date), compact)


@vedic_app.command("nakshatras")
def vedic_nakshatras(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "whole_sign",
    zodiac_framework: ZodiacFrameworkOption = "sidereal",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Calculate Vedic nakshatra positions using sidereal longitude.

    Examples:
      stella vedic nakshatras --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --compact
      cat birth.json | stella vedic nakshatras --stdin --compact
    """
    args, _ = resolve_common_args(
        command_name="vedic nakshatras",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella vedic nakshatras --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York',
    )
    emit_payload(nakshatra_payload(args), compact)


@arabic_app.command("lots")
def arabic_lots(
    name: MaybeNameOption = None,
    date: MaybeDateOption = None,
    time: MaybeTimeOption = None,
    lat: MaybeLatOption = None,
    lng: MaybeLngOption = None,
    tz: MaybeTimezoneOption = None,
    lots: Annotated[Optional[str], typer.Option("--lots", help="Comma-separated: fortune,spirit,amoris,fidei")] = None,
    input_file: InputFileOption = None,
    use_stdin: UseStdinOption = False,
    house_system: HouseSystemOption = "placidus",
    zodiac_framework: ZodiacFrameworkOption = "tropical",
    orb_policy: OrbPolicyOption = "default",
    timezone_strategy: TimezoneStrategyOption = "explicit_tz_str",
    compact: CompactOption = False,
) -> None:
    """Compute Arabic Lots as structured data.

    Examples:
      stella arabic lots --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --lots fortune,spirit --compact
      cat lots_input.json | stella arabic lots --stdin --compact
    """
    args, payload = resolve_common_args(
        command_name="arabic lots",
        use_stdin=use_stdin,
        input_file=input_file,
        name=name,
        date=date,
        time=time,
        lat=lat,
        lng=lng,
        tz=tz,
        house_system=house_system,
        zodiac_framework=zodiac_framework,
        orb_policy=orb_policy,
        timezone_strategy=timezone_strategy,
        example='stella arabic lots --name "Avery Example" --date 1990-06-15 --time 14:30 --lat 40.7128 --lng -74.0060 --tz America/New_York --lots fortune,spirit',
    )
    resolved_lots = lots if lots is not None else payload.get("lots", "fortune,spirit")
    emit_payload(arabic_lots_payload(args, resolved_lots), compact)


@validate_app.callback()
def validate_root(
    ctx: typer.Context,
    chart_file: Annotated[Optional[Path], typer.Option("--chart-file", exists=True, dir_okay=False, readable=True, resolve_path=True, help="Path to chart JSON")] = None,
    claims_file: Annotated[Optional[Path], typer.Option("--claims-file", exists=True, dir_okay=False, readable=True, resolve_path=True, help="Path to claims JSON")] = None,
    use_stdin: UseStdinOption = False,
    compact: CompactOption = False,
) -> None:
    """Validate structured agent claims.

    Examples:
      stella validate claims --chart-file chart.json --claims-file claims.json --compact
      cat bundle.json | stella validate claims --stdin --compact
      stella chart natal ... --compact | stella validate --stdin --claims-file claims.json --compact
    """
    if ctx.invoked_subcommand is not None:
        return
    chart_payload, claims = resolve_validate_input(chart_file=chart_file, claims_file=claims_file, use_stdin=use_stdin)
    emit_validation_payload(str(chart_file or "stdin"), str(claims_file or "stdin"), chart_payload, claims, compact)


@validate_app.command("claims")
def validate_claims_command(
    chart_file: Annotated[Optional[Path], typer.Option("--chart-file", exists=True, dir_okay=False, readable=True, resolve_path=True, help="Path to chart JSON")] = None,
    claims_file: Annotated[Optional[Path], typer.Option("--claims-file", exists=True, dir_okay=False, readable=True, resolve_path=True, help="Path to claims JSON")] = None,
    use_stdin: UseStdinOption = False,
    compact: CompactOption = False,
) -> None:
    """Validate a chart payload against a structured claims array.

    Examples:
      stella validate claims --chart-file chart.json --claims-file claims.json --compact
      cat claims.json | stella validate claims --stdin --chart-file chart.json --compact
      cat chart.json | stella validate claims --stdin --claims-file claims.json --compact
    """
    chart_payload, claims = resolve_validate_input(chart_file=chart_file, claims_file=claims_file, use_stdin=use_stdin)
    emit_validation_payload(str(chart_file or "stdin"), str(claims_file or "stdin"), chart_payload, claims, compact)


# Legacy aliases kept for compatibility. Hidden so agents learn the grouped surface.
app.command("natal", hidden=True)(chart_natal)
app.command("context", hidden=True)(chart_context)
app.command("daily-snapshot", hidden=True)(chart_snapshot)
app.command("solar-return", hidden=True)(chart_solar_return)
app.command("lunar-return", hidden=True)(chart_lunar_return)
app.command("synastry", hidden=True)(chart_synastry)
app.command("transits", hidden=True)(timing_transits)
app.command("arabic-lots", hidden=True)(arabic_lots)
app.command("nakshatras", hidden=True)(vedic_nakshatras)
app.command("dasas", hidden=True)(timing_dasas)


def main() -> None:
    try:
        app()
    except KeyboardInterrupt:
        typer.secho("Interrupted.", fg=typer.colors.YELLOW, err=True)
        raise SystemExit(130)


if __name__ == "__main__":
    main()
