from __future__ import annotations

import json
from pathlib import Path
from typing import Any

TRADITIONAL_RULERS = {
    "aries": "Mars",
    "taurus": "Venus",
    "gemini": "Mercury",
    "cancer": "Moon",
    "leo": "Sun",
    "virgo": "Mercury",
    "libra": "Venus",
    "scorpio": "Mars",
    "sagittarius": "Jupiter",
    "capricorn": "Saturn",
    "aquarius": "Saturn",
    "pisces": "Jupiter",
}

EXALTATIONS = {
    "Sun": "Ari",
    "Moon": "Tau",
    "Mercury": "Vir",
    "Venus": "Pis",
    "Mars": "Cap",
    "Jupiter": "Can",
    "Saturn": "Lib",
}

PLANET_ORB_GROUPS = {
    "Sun": ("luminary", 10.0),
    "Moon": ("luminary", 10.0),
    "Mercury": ("personal", 7.0),
    "Venus": ("personal", 7.0),
    "Mars": ("personal", 7.0),
    "Jupiter": ("social", 7.0),
    "Saturn": ("social", 7.0),
    "Uranus": ("outer", 5.0),
    "Neptune": ("outer", 5.0),
    "Pluto": ("outer", 5.0),
}

HOUSE_NUMBERS = {
    "First_House": 1,
    "Second_House": 2,
    "Third_House": 3,
    "Fourth_House": 4,
    "Fifth_House": 5,
    "Sixth_House": 6,
    "Seventh_House": 7,
    "Eighth_House": 8,
    "Ninth_House": 9,
    "Tenth_House": 10,
    "Eleventh_House": 11,
    "Twelfth_House": 12,
}


def load_json_file(path: str) -> Any:
    return json.loads(Path(path).read_text())


def _extract_chart(chart_payload: dict[str, Any]) -> dict[str, Any]:
    if "result" in chart_payload:
        return chart_payload["result"]
    return chart_payload


def _chart_sect(planets: dict[str, Any]) -> str:
    sun_house = planets["sun"]["house"]
    house_num = HOUSE_NUMBERS.get(sun_house, 0)
    return "DIURNAL" if house_num >= 7 else "NOCTURNAL"


def _dignity_for(planet: str, sign: str) -> str:
    normalized_sign = sign[:3].title()
    if EXALTATIONS.get(planet) == normalized_sign:
        return "EXALTED"
    domicile = TRADITIONAL_RULERS.get(
        {
            "Ari": "aries",
            "Tau": "taurus",
            "Gem": "gemini",
            "Can": "cancer",
            "Leo": "leo",
            "Vir": "virgo",
            "Lib": "libra",
            "Sco": "scorpio",
            "Sag": "sagittarius",
            "Cap": "capricorn",
            "Aqu": "aquarius",
            "Pis": "pisces",
        }[normalized_sign]
    )
    if domicile == planet:
        return "DOMICILE"
    return "PEREGRINE"


def validate_claims(chart_payload: dict[str, Any], claims: list[dict[str, Any]]) -> dict[str, Any]:
    chart = _extract_chart(chart_payload)
    planets = chart["planets"]
    aspects = chart.get("aspects", [])
    findings: list[dict[str, Any]] = []

    for claim in claims:
        claim_type = claim["type"]
        if claim_type == "ruler":
            sign = claim["subject"].lower()
            expected = TRADITIONAL_RULERS.get(sign)
            actual = claim["value"]
            valid = expected == actual
            findings.append(
                {
                    "type": "ruler",
                    "claim": claim,
                    "expected": expected,
                    "status": "VALID" if valid else "ERROR",
                    "message": (
                        f"{actual} correctly rules {claim['subject']}."
                        if valid
                        else f"{claim['subject']} is ruled by {expected}, not {actual}."
                    ),
                }
            )
        elif claim_type == "house":
            planet_key = claim["subject"].lower()
            expected = planets[planet_key]["house"]
            actual = claim["value"]
            valid = expected == actual
            findings.append(
                {
                    "type": "house",
                    "claim": claim,
                    "expected": expected,
                    "status": "VALID" if valid else "ERROR",
                    "message": (
                        f"{claim['subject']} is in {expected}."
                        if valid
                        else f"{claim['subject']} is in {expected}, not {actual}."
                    ),
                }
            )
        elif claim_type == "aspect":
            pairs = {claim["planet_a"], claim["planet_b"]}
            match = next(
                (
                    aspect
                    for aspect in aspects
                    if {aspect["planet_a"], aspect["planet_b"]} == pairs and aspect["aspect"] == claim["aspect"]
                ),
                None,
            )
            if match is None:
                findings.append(
                    {
                        "type": "aspect",
                        "claim": claim,
                        "status": "ERROR",
                        "message": "Aspect not found in chart data.",
                    }
                )
                continue
            orb_limit = min(
                PLANET_ORB_GROUPS.get(claim["planet_a"], ("outer", 5.0))[1],
                PLANET_ORB_GROUPS.get(claim["planet_b"], ("outer", 5.0))[1],
            )
            valid = match["orb"] <= orb_limit
            findings.append(
                {
                    "type": "aspect",
                    "claim": claim,
                    "expected_orb": match["orb"],
                    "max_orb": orb_limit,
                    "status": "VALID" if valid else "ERROR",
                    "message": (
                        f"Aspect orb {match['orb']:.2f} is within {orb_limit:.2f}."
                        if valid
                        else f"Aspect orb {match['orb']:.2f} exceeds {orb_limit:.2f}."
                    ),
                }
            )
        elif claim_type == "dignity":
            planet = claim["subject"]
            sign = claim["sign"]
            expected = _dignity_for(planet, sign)
            actual = claim["value"].upper()
            valid = expected == actual
            findings.append(
                {
                    "type": "dignity",
                    "claim": claim,
                    "expected": expected,
                    "status": "VALID" if valid else "ERROR",
                    "message": (
                        f"{planet} in {sign} is {expected}."
                        if valid
                        else f"{planet} in {sign} is {expected}, not {actual}."
                    ),
                }
            )
        elif claim_type == "sect":
            expected = _chart_sect(planets)
            actual = claim["value"].upper()
            valid = expected == actual
            findings.append(
                {
                    "type": "sect",
                    "claim": claim,
                    "expected": expected,
                    "status": "VALID" if valid else "ERROR",
                    "message": (
                        f"Chart sect is {expected}."
                        if valid
                        else f"Chart sect is {expected}, not {actual}."
                    ),
                }
            )
        else:
            findings.append(
                {
                    "type": claim_type,
                    "claim": claim,
                    "status": "ERROR",
                    "message": f"Unsupported claim type: {claim_type}.",
                }
            )

    errors = [finding for finding in findings if finding["status"] == "ERROR"]
    return {
        "claims": findings,
        "summary": {
            "total_claims": len(findings),
            "valid": len(findings) - len(errors),
            "errors": len(errors),
            "validation_status": "PASSED" if not errors else "BLOCKED",
        },
        "errors_to_fix": [finding["message"] for finding in errors],
    }
