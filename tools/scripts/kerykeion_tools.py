#!/usr/bin/env python3
"""
Kerykeion Astrology Tools
=========================
Python wrapper for the Kerykeion library providing astrological calculations.
This replaces the Astrovisor MCP for natal charts, progressions, and lunar returns.

Usage:
    python kerykeion_tools.py natal --name "Name" --date "1990-05-15" --time "14:30" \
        --lat 40.7128 --lng -74.006 --tz "America/New_York"
    
    python kerykeion_tools.py context --name "Name" --date "1990-05-15" --time "14:30" \
        --lat 40.7128 --lng -74.006 --tz "America/New_York"
    
    python kerykeion_tools.py solar-return --name "Name" --date "1990-05-15" --time "14:30" \
        --lat 40.7128 --lng -74.006 --tz "America/New_York" --year 2025
    
    python kerykeion_tools.py lunar-return --name "Name" --date "1990-05-15" --time "14:30" \
        --lat 40.7128 --lng -74.006 --tz "America/New_York" --target-date "2025-02-01"
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kerykeion import to_context
from kerykeion.chart_data_factory import ChartDataFactory
from tools.kerykeion_adapter import ORB_POLICIES, BirthData, ChartSettings, KerykeionAdapter


def _build_settings(args) -> ChartSettings:
    return ChartSettings(
        house_system=args.house_system,
        zodiac_framework=args.zodiac_framework,
        orb_policy=args.orb_policy,
        timezone_strategy=args.timezone_strategy,
        online=False,
    )


def _build_adapter(args) -> KerykeionAdapter:
    return KerykeionAdapter(settings=_build_settings(args))


def create_subject(args):
    """Create an AstrologicalSubject from command line arguments."""
    adapter = _build_adapter(args)
    birth = BirthData(
        name=args.name,
        date=args.date,
        time=args.time,
        lng=args.lng,
        lat=args.lat,
        tz_str=args.tz,
    )
    return adapter.create_subject(birth)


def get_planet_data(planet):
    """Extract essential data from a planet object or dict."""
    # Handle both dict (from return models) and object (from natal subjects)
    if isinstance(planet, dict):
        return {
            "name": planet.get("name", ""),
            "sign": planet.get("sign", ""),
            "sign_num": planet.get("sign_num", 0),
            "position": round(planet.get("position", 0), 2),
            "abs_pos": round(planet.get("abs_pos", 0), 2),
            "house": planet.get("house", ""),
            "retrograde": planet.get("retrograde", False),
            "element": planet.get("element", ""),
            "quality": planet.get("quality", ""),
        }
    else:
        return {
            "name": planet.name,
            "sign": planet.sign,
            "sign_num": planet.sign_num,
            "position": round(planet.position, 2),
            "abs_pos": round(planet.abs_pos, 2),
            "house": planet.house,
            "retrograde": planet.retrograde,
            "element": planet.element,
            "quality": planet.quality,
        }


def get_house_data(house):
    """Extract essential data from a house object."""
    return {
        "name": house.name,
        "sign": house.sign,
        "position": round(house.position, 2),
        "abs_pos": round(house.abs_pos, 2),
    }


def natal_chart(args):
    """Generate natal chart data as JSON."""
    adapter = _build_adapter(args)
    birth = BirthData(
        name=args.name,
        date=args.date,
        time=args.time,
        lng=args.lng,
        lat=args.lat,
        tz_str=args.tz,
    )
    result = adapter.natal_chart(birth)
    print(json.dumps(result, indent=2))


def daily_snapshot(args):
    """Generate a normalized daily sky snapshot as JSON."""
    adapter = _build_adapter(args)
    birth = BirthData(
        name=args.name,
        date=args.date,
        time=args.time,
        lng=args.lng,
        lat=args.lat,
        tz_str=args.tz,
    )
    result = adapter.snapshot_chart(birth)
    print(json.dumps(result, indent=2))


def ai_context(args):
    """Generate AI-ready context string for LLM consumption."""
    subject = create_subject(args)
    context = to_context(subject)
    print(context)


def solar_return(args):
    """Calculate solar return chart for a given year."""
    from kerykeion.planetary_return_factory import PlanetaryReturnFactory
    
    subject = create_subject(args)
    
    # Use solar return specific location if provided, otherwise default to birth location
    sr_lat = args.sr_lat if args.sr_lat is not None else args.lat
    sr_lng = args.sr_lng if args.sr_lng is not None else args.lng
    sr_tz = args.sr_tz if args.sr_tz is not None else args.tz
    
    # Create solar return
    return_factory = PlanetaryReturnFactory(
        subject,
        lng=sr_lng,
        lat=sr_lat,
        tz_str=sr_tz,
        online=False
    )
    # Get the birth month and day for the solar return
    date_parts = args.date.split("-")
    sr = return_factory.next_return_from_date(args.year, int(date_parts[1]), int(date_parts[2]), return_type="Solar")
    
    # Extract date from ISO formatted datetime
    sr_date = sr.iso_formatted_local_datetime.split("T")[0]
    
    # Handle both dict and object access for angles
    if isinstance(sr.first_house, dict):
        sr_asc_sign = sr.first_house.get("sign", "")
        sr_asc_degree = round(sr.first_house.get("position", 0), 2)
        sr_mc_sign = sr.tenth_house.get("sign", "")
        sr_mc_degree = round(sr.tenth_house.get("position", 0), 2)
        sr_desc_sign = sr.seventh_house.get("sign", "")
        sr_desc_degree = round(sr.seventh_house.get("position", 0), 2)
        sr_ic_sign = sr.fourth_house.get("sign", "")
        sr_ic_degree = round(sr.fourth_house.get("position", 0), 2)
    else:
        sr_asc_sign = sr.first_house.sign
        sr_asc_degree = round(sr.first_house.position, 2)
        sr_mc_sign = sr.tenth_house.sign
        sr_mc_degree = round(sr.tenth_house.position, 2)
        sr_desc_sign = sr.seventh_house.sign
        sr_desc_degree = round(sr.seventh_house.position, 2)
        sr_ic_sign = sr.fourth_house.sign
        sr_ic_degree = round(sr.fourth_house.position, 2)
    
    result = {
        "status": "OK",
        "type": "solar_return",
        "name": args.name,
        "year": args.year,
        "solar_return_date": sr_date,
        "angles": {
            "asc": {
                "sign": sr_asc_sign,
                "degree": sr_asc_degree,
                "full": f"{sr_asc_sign} {sr_asc_degree}°"
            },
            "mc": {
                "sign": sr_mc_sign,
                "degree": sr_mc_degree,
                "full": f"{sr_mc_sign} {sr_mc_degree}°"
            },
            "desc": {
                "sign": sr_desc_sign,
                "degree": sr_desc_degree,
                "full": f"{sr_desc_sign} {sr_desc_degree}°"
            },
            "ic": {
                "sign": sr_ic_sign,
                "degree": sr_ic_degree,
                "full": f"{sr_ic_sign} {sr_ic_degree}°"
            }
        },
        "planets": {
            "sun": get_planet_data(sr.sun),
            "moon": get_planet_data(sr.moon),
            "mercury": get_planet_data(sr.mercury),
            "venus": get_planet_data(sr.venus),
            "mars": get_planet_data(sr.mars),
            "jupiter": get_planet_data(sr.jupiter),
            "saturn": get_planet_data(sr.saturn),
            "uranus": get_planet_data(sr.uranus),
            "neptune": get_planet_data(sr.neptune),
            "pluto": get_planet_data(sr.pluto),
        },
    }
    
    # Add nodes and Chiron if available
    true_nn = getattr(sr, "true_north_lunar_node", None)
    true_sn = getattr(sr, "true_south_lunar_node", None)
    mean_nn = getattr(sr, "mean_north_lunar_node", None)
    mean_sn = getattr(sr, "mean_south_lunar_node", None)

    if true_nn:
        result["planets"]["north_node"] = get_planet_data(true_nn)
        result["planets"]["north_node_source"] = "true"
    elif mean_nn:
        result["planets"]["north_node"] = get_planet_data(mean_nn)
        result["planets"]["north_node_source"] = "mean"

    if true_sn:
        result["planets"]["south_node"] = get_planet_data(true_sn)
        result["planets"]["south_node_source"] = "true"
    elif mean_sn:
        result["planets"]["south_node"] = get_planet_data(mean_sn)
        result["planets"]["south_node_source"] = "mean"

    if mean_nn:
        result["planets"]["north_node_mean"] = get_planet_data(mean_nn)
    if mean_sn:
        result["planets"]["south_node_mean"] = get_planet_data(mean_sn)

    pof = getattr(sr, "pars_fortunae", None)
    if pof:
        result["planets"]["part_of_fortune"] = get_planet_data(pof)
    ceres = getattr(sr, "ceres", None)
    if ceres:
        result["planets"]["ceres"] = get_planet_data(ceres)

    if hasattr(sr, 'chiron') and sr.chiron:
        result["planets"]["chiron"] = get_planet_data(sr.chiron)
    
    print(json.dumps(result, indent=2))


def lunar_return(args):
    """Calculate lunar return chart for a target date."""
    from kerykeion.planetary_return_factory import PlanetaryReturnFactory
    
    subject = create_subject(args)
    target = datetime.strptime(args.target_date, "%Y-%m-%d")
    
    # Create lunar return
    return_factory = PlanetaryReturnFactory(
        subject,
        lng=args.lng,
        lat=args.lat,
        tz_str=args.tz,
        online=False
    )
    lr = return_factory.next_return_from_date(target.year, target.month, target.day, return_type="Lunar")
    
    # Extract date from ISO formatted datetime
    lr_date = lr.iso_formatted_local_datetime.split("T")[0]
    
    # Handle both dict and object access
    if isinstance(lr.first_house, dict):
        lr_asc_sign = lr.first_house.get("sign", "")
        lr_mc_sign = lr.tenth_house.get("sign", "")
    else:
        lr_asc_sign = lr.first_house.sign
        lr_mc_sign = lr.tenth_house.sign
    
    result = {
        "status": "OK",
        "type": "lunar_return",
        "name": args.name,
        "target_month": args.target_date,
        "lunar_return_date": lr_date,
        "lr_asc": lr_asc_sign,
        "lr_mc": lr_mc_sign,
        "planets": {
            "moon": get_planet_data(lr.moon),
            "sun": get_planet_data(lr.sun),
            "mercury": get_planet_data(lr.mercury),
            "venus": get_planet_data(lr.venus),
            "mars": get_planet_data(lr.mars),
        },
    }
    
    print(json.dumps(result, indent=2))


def synastry(args):
    """Calculate synastry between two charts."""
    # Parse first person
    date1 = args.date.split("-")
    time1 = args.time.split(":")
    
    person1 = AstrologicalSubjectFactory.from_birth_data(
        name=args.name,
        year=int(date1[0]),
        month=int(date1[1]),
        day=int(date1[2]),
        hour=int(time1[0]),
        minute=int(time1[1]),
        lng=args.lng,
        lat=args.lat,
        tz_str=args.tz,
        online=False,
    )
    
    # Parse second person
    date2 = args.date2.split("-")
    time2 = args.time2.split(":")
    
    person2 = AstrologicalSubjectFactory.from_birth_data(
        name=args.name2,
        year=int(date2[0]),
        month=int(date2[1]),
        day=int(date2[2]),
        hour=int(time2[0]),
        minute=int(time2[1]),
        lng=args.lng2,
        lat=args.lat2,
        tz_str=args.tz2,
        online=False,
    )
    
    # Get synastry data
    synastry_data = ChartDataFactory.create_synastry_chart_data(person1.model(), person2.model())
    
    result = {
        "status": "OK",
        "type": "synastry",
        "person1": {
            "name": args.name,
            "sun": get_planet_data(person1.sun),
            "moon": get_planet_data(person1.moon),
            "venus": get_planet_data(person1.venus),
            "mars": get_planet_data(person1.mars),
            "asc": person1.first_house.sign,
        },
        "person2": {
            "name": args.name2,
            "sun": get_planet_data(person2.sun),
            "moon": get_planet_data(person2.moon),
            "venus": get_planet_data(person2.venus),
            "mars": get_planet_data(person2.mars),
            "asc": person2.first_house.sign,
        },
    }
    
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(
        description="Kerykeion Astrology Tools - Local astrology calculations",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Common arguments for birth data
    def add_birth_args(p):
        p.add_argument("--name", required=True, help="Person's name")
        p.add_argument("--date", required=True, help="Birth date (YYYY-MM-DD)")
        p.add_argument("--time", required=True, help="Birth time (HH:MM)")
        p.add_argument("--lat", type=float, required=True, help="Latitude")
        p.add_argument("--lng", type=float, required=True, help="Longitude")
        p.add_argument("--tz", required=True, help="Timezone (e.g., America/New_York)")
        p.add_argument("--house-system", default="placidus", help="House system")
        p.add_argument(
            "--zodiac-framework",
            default="tropical",
            choices=["tropical", "sidereal"],
            help="Zodiac framework",
        )
        p.add_argument(
            "--orb-policy",
            default="default",
            choices=sorted(ORB_POLICIES.keys()),
            help="Aspect orb policy",
        )
        p.add_argument(
            "--timezone-strategy",
            default="explicit_tz_str",
            help="Timezone strategy label",
        )
    
    # Natal chart
    natal_parser = subparsers.add_parser("natal", help="Generate natal chart data")
    add_birth_args(natal_parser)

    snapshot_parser = subparsers.add_parser(
        "daily-snapshot", help="Generate a normalized daily sky snapshot"
    )
    add_birth_args(snapshot_parser)
    
    # AI Context
    context_parser = subparsers.add_parser("context", help="Generate AI-ready context")
    add_birth_args(context_parser)
    
    # Solar Return
    sr_parser = subparsers.add_parser("solar-return", help="Calculate solar return")
    add_birth_args(sr_parser)
    sr_parser.add_argument("--year", type=int, required=True, help="Solar return year")
    sr_parser.add_argument("--sr-lat", type=float, help="Solar return latitude (if different from birth)")
    sr_parser.add_argument("--sr-lng", type=float, help="Solar return longitude (if different from birth)")
    sr_parser.add_argument("--sr-tz", help="Solar return timezone (if different from birth)")
    
    # Lunar Return
    lr_parser = subparsers.add_parser("lunar-return", help="Calculate lunar return")
    add_birth_args(lr_parser)
    lr_parser.add_argument("--target-date", required=True, help="Target date (YYYY-MM-DD)")
    
    # Synastry
    syn_parser = subparsers.add_parser("synastry", help="Calculate synastry")
    add_birth_args(syn_parser)
    syn_parser.add_argument("--name2", required=True, help="Second person's name")
    syn_parser.add_argument("--date2", required=True, help="Second birth date")
    syn_parser.add_argument("--time2", required=True, help="Second birth time")
    syn_parser.add_argument("--lat2", type=float, required=True, help="Second latitude")
    syn_parser.add_argument("--lng2", type=float, required=True, help="Second longitude")
    syn_parser.add_argument("--tz2", required=True, help="Second timezone")
    
    args = parser.parse_args()
    
    if args.command == "natal":
        natal_chart(args)
    elif args.command == "daily-snapshot":
        daily_snapshot(args)
    elif args.command == "context":
        ai_context(args)
    elif args.command == "solar-return":
        solar_return(args)
    elif args.command == "lunar-return":
        lunar_return(args)
    elif args.command == "synastry":
        synastry(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
