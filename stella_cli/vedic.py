from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
from typing import Any

import swisseph as swe

NAKSHATRA_SIZE = 360.0 / 27.0
PADA_SIZE = NAKSHATRA_SIZE / 4.0
SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]

NAKSHATRAS = [
    {"name": "Ashwini", "ruler": "Ketu", "deity": "Ashwini Kumaras", "symbol": "Horse head", "guna": "Rajas"},
    {"name": "Bharani", "ruler": "Venus", "deity": "Yama", "symbol": "Womb", "guna": "Rajas"},
    {"name": "Krittika", "ruler": "Sun", "deity": "Agni", "symbol": "Razor", "guna": "Rajas"},
    {"name": "Rohini", "ruler": "Moon", "deity": "Brahma", "symbol": "Chariot", "guna": "Rajas"},
    {"name": "Mrigashira", "ruler": "Mars", "deity": "Soma", "symbol": "Deer head", "guna": "Tamas"},
    {"name": "Ardra", "ruler": "Rahu", "deity": "Rudra", "symbol": "Teardrop", "guna": "Tamas"},
    {"name": "Punarvasu", "ruler": "Jupiter", "deity": "Aditi", "symbol": "Quiver", "guna": "Sattva"},
    {"name": "Pushya", "ruler": "Saturn", "deity": "Brihaspati", "symbol": "Flower", "guna": "Tamas"},
    {"name": "Ashlesha", "ruler": "Mercury", "deity": "Naga", "symbol": "Serpent", "guna": "Sattva"},
    {"name": "Magha", "ruler": "Ketu", "deity": "Pitris", "symbol": "Throne", "guna": "Tamas"},
    {"name": "Purva Phalguni", "ruler": "Venus", "deity": "Bhaga", "symbol": "Front of bed", "guna": "Tamas"},
    {"name": "Uttara Phalguni", "ruler": "Sun", "deity": "Aryaman", "symbol": "Back of bed", "guna": "Tamas"},
    {"name": "Hasta", "ruler": "Moon", "deity": "Savitar", "symbol": "Hand", "guna": "Sattva"},
    {"name": "Chitra", "ruler": "Mars", "deity": "Tvashtar", "symbol": "Jewel", "guna": "Tamas"},
    {"name": "Swati", "ruler": "Rahu", "deity": "Vayu", "symbol": "Coral", "guna": "Tamas"},
    {"name": "Vishakha", "ruler": "Jupiter", "deity": "Indra-Agni", "symbol": "Arch", "guna": "Sattva"},
    {"name": "Anuradha", "ruler": "Saturn", "deity": "Mitra", "symbol": "Lotus", "guna": "Tamas"},
    {"name": "Jyeshtha", "ruler": "Mercury", "deity": "Indra", "symbol": "Earring", "guna": "Sattva"},
    {"name": "Mula", "ruler": "Ketu", "deity": "Nirriti", "symbol": "Roots", "guna": "Tamas"},
    {"name": "Purva Ashadha", "ruler": "Venus", "deity": "Apah", "symbol": "Fan", "guna": "Sattva"},
    {"name": "Uttara Ashadha", "ruler": "Sun", "deity": "Vishvadevas", "symbol": "Elephant tusk", "guna": "Sattva"},
    {"name": "Shravana", "ruler": "Moon", "deity": "Vishnu", "symbol": "Ear", "guna": "Tamas"},
    {"name": "Dhanishta", "ruler": "Mars", "deity": "Vasus", "symbol": "Drum", "guna": "Tamas"},
    {"name": "Shatabhisha", "ruler": "Rahu", "deity": "Varuna", "symbol": "Circle", "guna": "Sattva"},
    {"name": "Purva Bhadrapada", "ruler": "Jupiter", "deity": "Ajaikapada", "symbol": "Front of funeral cot", "guna": "Sattva"},
    {"name": "Uttara Bhadrapada", "ruler": "Saturn", "deity": "Ahirbudhnya", "symbol": "Back of funeral cot", "guna": "Tamas"},
    {"name": "Revati", "ruler": "Mercury", "deity": "Pushan", "symbol": "Fish", "guna": "Sattva"},
]

DASA_ORDER = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
DASA_YEARS = {"Ketu": 7, "Venus": 20, "Sun": 6, "Moon": 10, "Mars": 7, "Rahu": 18, "Jupiter": 16, "Saturn": 19, "Mercury": 17}
TARA_BALA_NAMES = {
    1: "Janma",
    2: "Sampat",
    3: "Vipat",
    4: "Kshema",
    5: "Pratyak",
    6: "Sadhana",
    7: "Naidhana",
    8: "Mitra",
    9: "Param Mitra",
}


@dataclass(frozen=True)
class Period:
    lord: str
    start: str
    end: str
    years: float


def _utc_julian_day(local_dt: datetime) -> float:
    utc_dt = local_dt.astimezone(ZoneInfo("UTC"))
    hour = utc_dt.hour + utc_dt.minute / 60 + utc_dt.second / 3600
    return swe.julday(utc_dt.year, utc_dt.month, utc_dt.day, hour)


def ayanamsa_for_input(date_str: str, time_str: str, tz_name: str) -> float:
    year, month, day = (int(part) for part in date_str.split("-"))
    hour, minute = (int(part) for part in time_str.split(":"))
    local_dt = datetime(year, month, day, hour, minute, tzinfo=ZoneInfo(tz_name))
    return float(swe.get_ayanamsa_ut(_utc_julian_day(local_dt)))


def tropical_to_sidereal(abs_pos: float, ayanamsa: float) -> float:
    return (abs_pos - ayanamsa) % 360.0


def sign_name(longitude: float) -> str:
    return SIGNS[int(longitude / 30.0) % 12]


def navamsa_sign(longitude: float) -> str:
    sign_index = int(longitude / 30.0)
    sign_modality = sign_index % 3  # 0 movable, 1 fixed, 2 dual
    if sign_modality == 0:
        start = sign_index
    elif sign_modality == 1:
        start = (sign_index + 8) % 12
    else:
        start = (sign_index + 4) % 12
    pada = int((longitude % 30.0) / PADA_SIZE)
    return SIGNS[(start + pada) % 12]


def nakshatra_for_longitude(longitude: float) -> dict[str, Any]:
    index = int(longitude / NAKSHATRA_SIZE) % 27
    offset = longitude % NAKSHATRA_SIZE
    pada = int(offset / PADA_SIZE) + 1
    data = dict(NAKSHATRAS[index])
    data.update(
        {
            "index": index + 1,
            "pada": pada,
            "degrees_into_nakshatra": round(offset, 4),
            "degrees_remaining": round(NAKSHATRA_SIZE - offset, 4),
            "navamsa_sign": navamsa_sign(longitude),
        }
    )
    return data


def compute_nakshatra_payload(chart: dict[str, Any], date_str: str, time_str: str, tz_name: str) -> dict[str, Any]:
    ayanamsa = ayanamsa_for_input(date_str, time_str, tz_name)
    points = {}
    for point_name, data in chart["planets"].items():
        if not isinstance(data, dict) or "abs_pos" not in data or "name" not in data:
            continue
        sidereal_longitude = tropical_to_sidereal(data["abs_pos"], ayanamsa)
        points[point_name] = {
            "name": data["name"],
            "sidereal_abs_pos": round(sidereal_longitude, 4),
            "sidereal_sign": sign_name(sidereal_longitude),
            "nakshatra": nakshatra_for_longitude(sidereal_longitude),
        }

    asc_abs_pos = chart["houses"]["first_house"]["abs_pos"]
    lagna_longitude = tropical_to_sidereal(asc_abs_pos, ayanamsa)
    lagna = {
        "sidereal_abs_pos": round(lagna_longitude, 4),
        "sidereal_sign": sign_name(lagna_longitude),
        "nakshatra": nakshatra_for_longitude(lagna_longitude),
    }

    moon_index = points["moon"]["nakshatra"]["index"]
    tara_bala = []
    for idx, nak in enumerate(NAKSHATRAS, start=1):
        position = ((idx - moon_index) % 9) + 1
        tara_bala.append({"nakshatra": nak["name"], "tara_bala": TARA_BALA_NAMES[position], "position": position})

    return {
        "ayanamsa": round(ayanamsa, 4),
        "janma_nakshatra": points["moon"]["nakshatra"],
        "lagna_nakshatra": lagna["nakshatra"],
        "sun_nakshatra": points["sun"]["nakshatra"],
        "planet_positions": points,
        "lagna": lagna,
        "tara_bala": tara_bala,
    }


def _add_years_fraction(start: datetime, years: float) -> datetime:
    return start + timedelta(days=years * 365.25)


def _sequence_from_lord(start_lord: str) -> list[str]:
    idx = DASA_ORDER.index(start_lord)
    return DASA_ORDER[idx:] + DASA_ORDER[:idx]


def _periods_from_start(start_dt: datetime, start_lord: str, balance_years: float, max_years: float) -> list[Period]:
    periods = []
    current = start_dt
    periods.append(Period(start_lord, current.date().isoformat(), _add_years_fraction(current, balance_years).date().isoformat(), round(balance_years, 4)))
    current = _add_years_fraction(current, balance_years)
    total = balance_years
    order = _sequence_from_lord(start_lord)[1:]
    while total < max_years:
        for lord in order:
            years = float(DASA_YEARS[lord])
            end = _add_years_fraction(current, years)
            periods.append(Period(lord, current.date().isoformat(), end.date().isoformat(), years))
            current = end
            total += years
            if total >= max_years:
                break
        order = DASA_ORDER
    return periods


def _find_period(reference: datetime, periods: list[Period]) -> Period:
    reference_naive = reference.replace(tzinfo=None)
    for period in periods:
        start = datetime.fromisoformat(period.start)
        end = datetime.fromisoformat(period.end)
        if start <= reference_naive <= end:
            return period
    return periods[-1]


def _sub_periods(parent_start: datetime, parent_years: float, start_lord: str) -> list[Period]:
    current = parent_start
    periods = []
    for lord in _sequence_from_lord(start_lord):
        years = (parent_years * DASA_YEARS[lord]) / 120.0
        end = _add_years_fraction(current, years)
        periods.append(Period(lord, current.date().isoformat(), end.date().isoformat(), round(years, 4)))
        current = end
    return periods


def compute_dasa_payload(
    chart: dict[str, Any],
    date_str: str,
    time_str: str,
    tz_name: str,
    reference_date: str,
) -> dict[str, Any]:
    nak_payload = compute_nakshatra_payload(chart, date_str, time_str, tz_name)
    moon_nak = nak_payload["janma_nakshatra"]
    start_lord = moon_nak["ruler"]
    balance_years = (moon_nak["degrees_remaining"] / NAKSHATRA_SIZE) * DASA_YEARS[start_lord]

    year, month, day = (int(part) for part in date_str.split("-"))
    hour, minute = (int(part) for part in time_str.split(":"))
    birth_dt = datetime(year, month, day, hour, minute, tzinfo=ZoneInfo(tz_name))
    reference_dt = datetime.fromisoformat(reference_date).replace(tzinfo=ZoneInfo(tz_name))

    maha = _periods_from_start(birth_dt, start_lord, balance_years, 120.0)
    current_maha = _find_period(reference_dt, maha)
    current_maha_start = datetime.fromisoformat(current_maha.start).replace(tzinfo=ZoneInfo(tz_name))
    antar = _sub_periods(current_maha_start, current_maha.years, current_maha.lord)
    current_antar = _find_period(reference_dt, antar)
    current_antar_start = datetime.fromisoformat(current_antar.start).replace(tzinfo=ZoneInfo(tz_name))
    praty = _sub_periods(current_antar_start, current_antar.years, current_antar.lord)
    current_praty = _find_period(reference_dt, praty)

    return {
        "janma_nakshatra": moon_nak,
        "starting_dasa_lord": start_lord,
        "balance_at_birth_years": round(balance_years, 4),
        "reference_date": reference_date,
        "current_periods": {
            "mahadasa": current_maha.__dict__,
            "antardasa": current_antar.__dict__,
            "pratyantardasa": current_praty.__dict__,
        },
        "mahadasa_sequence": [period.__dict__ for period in maha],
    }
