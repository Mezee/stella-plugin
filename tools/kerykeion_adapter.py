#!/usr/bin/env python3
"""Adapter boundary for kerykeion-backed astrology calculations.

This module centralizes kerykeion usage so downstream report and skill code
can consume stable, repo-native structures.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Sequence

MAJOR_ASPECTS = (
    ("conjunction", 0.0, 5.0),
    ("sextile", 60.0, 4.0),
    ("square", 90.0, 4.0),
    ("trine", 120.0, 4.0),
    ("opposition", 180.0, 5.0),
)

ORB_POLICIES: dict[str, Sequence[tuple[str, float, float]]] = {
    "default": MAJOR_ASPECTS,
}

HOUSE_SYSTEM_IDENTIFIERS = {
    "placidus": "P",
    "koch": "K",
    "whole_sign": "W",
    "equal": "A",
    "regiomontanus": "R",
    "campanus": "C",
}

ZODIAC_FRAMEWORKS = {
    "tropical": "Tropical",
    "sidereal": "Sidereal",
}

DEFAULT_ACTIVE_POINTS = [
    "Sun",
    "Moon",
    "Mercury",
    "Venus",
    "Mars",
    "Jupiter",
    "Saturn",
    "Uranus",
    "Neptune",
    "Pluto",
    "True_North_Lunar_Node",
    "True_South_Lunar_Node",
    "Mean_North_Lunar_Node",
    "Mean_South_Lunar_Node",
    "Chiron",
    "Ceres",
    "Pars_Fortunae",
]
DEFAULT_ASPECT_POINTS = [
    "sun",
    "moon",
    "mercury",
    "venus",
    "mars",
    "jupiter",
    "saturn",
    "uranus",
    "neptune",
    "pluto",
]


@dataclass(frozen=True)
class ChartSettings:
    house_system: str = "placidus"
    zodiac_framework: str = "tropical"
    orb_policy: str = "default"
    timezone_strategy: str = "explicit_tz_str"
    online: bool = False


@dataclass(frozen=True)
class BirthData:
    name: str
    date: str
    time: str
    lat: float
    lng: float
    tz_str: str

    def parse(self) -> tuple[int, int, int, int, int]:
        try:
            year, month, day = (int(part) for part in self.date.split("-"))
            hour, minute = (int(part) for part in self.time.split(":"))
        except ValueError as exc:
            raise ValueError(
                "Invalid date/time format. Use YYYY-MM-DD and HH:MM."
            ) from exc
        return year, month, day, hour, minute


class KerykeionAdapter:
    """Repository-facing adapter for natal chart generation."""

    def __init__(
        self,
        settings: Optional[ChartSettings] = None,
        active_points: Optional[Sequence[str]] = None,
    ) -> None:
        self.settings = settings or ChartSettings()
        self._orb_policy_key = self.settings.orb_policy.strip().lower()
        self._house_system_key = self.settings.house_system.strip().lower()
        self._zodiac_framework_key = self.settings.zodiac_framework.strip().lower()
        if self._orb_policy_key not in ORB_POLICIES:
            supported = ", ".join(sorted(ORB_POLICIES))
            raise ValueError(
                f"Unsupported orb_policy '{self.settings.orb_policy}'. "
                f"Supported: {supported}."
            )
        if self._house_system_key not in HOUSE_SYSTEM_IDENTIFIERS:
            supported = ", ".join(sorted(HOUSE_SYSTEM_IDENTIFIERS))
            raise ValueError(
                f"Unsupported house_system '{self.settings.house_system}'. "
                f"Supported: {supported}."
            )
        if self._zodiac_framework_key not in ZODIAC_FRAMEWORKS:
            supported = ", ".join(sorted(ZODIAC_FRAMEWORKS))
            raise ValueError(
                f"Unsupported zodiac_framework '{self.settings.zodiac_framework}'. "
                f"Supported: {supported}."
            )
        self.active_points = list(active_points or DEFAULT_ACTIVE_POINTS)
        self._factory = self._load_factory()

    @staticmethod
    def _load_factory() -> Any:
        try:
            from kerykeion import AstrologicalSubjectFactory
        except ModuleNotFoundError as exc:
            raise RuntimeError(
                "kerykeion is not installed. Install dependencies from "
                "config/requirements.txt before using this adapter."
            ) from exc
        return AstrologicalSubjectFactory

    def create_subject(self, birth: BirthData) -> Any:
        year, month, day, hour, minute = birth.parse()
        return self._factory.from_birth_data(
            name=birth.name,
            year=year,
            month=month,
            day=day,
            hour=hour,
            minute=minute,
            lng=birth.lng,
            lat=birth.lat,
            tz_str=birth.tz_str,
            online=self.settings.online,
            active_points=self.active_points,
            zodiac_type=ZODIAC_FRAMEWORKS[self._zodiac_framework_key],
            houses_system_identifier=HOUSE_SYSTEM_IDENTIFIERS[self._house_system_key],
        )

    @staticmethod
    def normalize_planet(planet: Any) -> Dict[str, Any]:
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

    @staticmethod
    def normalize_house(house: Any) -> Dict[str, Any]:
        if isinstance(house, dict):
            source = house
            return {
                "name": source.get("name", ""),
                "sign": source.get("sign", ""),
                "position": round(source.get("position", 0.0), 2),
                "abs_pos": round(source.get("abs_pos", 0.0), 2),
            }

        return {
            "name": getattr(house, "name", ""),
            "sign": getattr(house, "sign", ""),
            "position": round(getattr(house, "position", 0.0), 2),
            "abs_pos": round(getattr(house, "abs_pos", 0.0), 2),
        }

    def natal_chart(self, birth: BirthData) -> Dict[str, Any]:
        subject = self.create_subject(birth)

        planets = {
            "sun": self.normalize_planet(subject.sun),
            "moon": self.normalize_planet(subject.moon),
            "mercury": self.normalize_planet(subject.mercury),
            "venus": self.normalize_planet(subject.venus),
            "mars": self.normalize_planet(subject.mars),
            "jupiter": self.normalize_planet(subject.jupiter),
            "saturn": self.normalize_planet(subject.saturn),
            "uranus": self.normalize_planet(subject.uranus),
            "neptune": self.normalize_planet(subject.neptune),
            "pluto": self.normalize_planet(subject.pluto),
        }

        true_nn = getattr(subject, "true_north_lunar_node", None)
        true_sn = getattr(subject, "true_south_lunar_node", None)
        mean_nn = getattr(subject, "mean_north_lunar_node", None)
        mean_sn = getattr(subject, "mean_south_lunar_node", None)
        pof = getattr(subject, "pars_fortunae", None)
        ceres = getattr(subject, "ceres", None)
        chiron = getattr(subject, "chiron", None)

        if true_nn:
            planets["north_node"] = self.normalize_planet(true_nn)
            planets["north_node_source"] = "true"
        elif mean_nn:
            planets["north_node"] = self.normalize_planet(mean_nn)
            planets["north_node_source"] = "mean"
        if true_sn:
            planets["south_node"] = self.normalize_planet(true_sn)
            planets["south_node_source"] = "true"
        elif mean_sn:
            planets["south_node"] = self.normalize_planet(mean_sn)
            planets["south_node_source"] = "mean"
        if mean_nn:
            planets["north_node_mean"] = self.normalize_planet(mean_nn)
        if mean_sn:
            planets["south_node_mean"] = self.normalize_planet(mean_sn)
        if pof:
            planets["part_of_fortune"] = self.normalize_planet(pof)
        if ceres:
            planets["ceres"] = self.normalize_planet(ceres)
        if chiron:
            planets["chiron"] = self.normalize_planet(chiron)

        houses = {
            "first_house": self.normalize_house(subject.first_house),
            "second_house": self.normalize_house(subject.second_house),
            "third_house": self.normalize_house(subject.third_house),
            "fourth_house": self.normalize_house(subject.fourth_house),
            "fifth_house": self.normalize_house(subject.fifth_house),
            "sixth_house": self.normalize_house(subject.sixth_house),
            "seventh_house": self.normalize_house(subject.seventh_house),
            "eighth_house": self.normalize_house(subject.eighth_house),
            "ninth_house": self.normalize_house(subject.ninth_house),
            "tenth_house": self.normalize_house(subject.tenth_house),
            "eleventh_house": self.normalize_house(subject.eleventh_house),
            "twelfth_house": self.normalize_house(subject.twelfth_house),
        }

        return {
            "status": "OK",
            "backend": "kerykeion",
            "config": {
                "house_system": self._house_system_key,
                "zodiac_framework": self._zodiac_framework_key,
                "orb_policy": self._orb_policy_key,
                "timezone_strategy": self.settings.timezone_strategy,
                "online": self.settings.online,
            },
            "name": birth.name,
            "birth_data": {
                "date": birth.date,
                "time": birth.time,
                "latitude": birth.lat,
                "longitude": birth.lng,
                "timezone": birth.tz_str,
            },
            "planets": planets,
            "houses": houses,
            "asc": houses["first_house"]["sign"],
            "mc": houses["tenth_house"]["sign"],
            "aspects": self.extract_major_aspects(
                planets, planet_order=DEFAULT_ASPECT_POINTS
            ),
        }

    @staticmethod
    def angular_distance(pos_a: float, pos_b: float) -> float:
        distance = abs(pos_a - pos_b)
        return round(min(distance, 360.0 - distance), 2)

    @classmethod
    def match_major_aspect(cls, distance: float) -> Optional[Dict[str, float]]:
        for aspect_name, angle, max_orb in MAJOR_ASPECTS:
            orb = abs(distance - angle)
            if orb <= max_orb:
                return {
                    "aspect": aspect_name,
                    "angle": angle,
                    "orb": round(orb, 2),
                    "max_orb": max_orb,
                }
        return None

    @classmethod
    def extract_major_aspects(
        cls,
        planets: Dict[str, Dict[str, Any]],
        planet_order: Optional[Sequence[str]] = None,
    ) -> list[Dict[str, Any]]:
        keys = [
            key
            for key in (planet_order or planets.keys())
            if key in planets and isinstance(planets[key], dict) and "abs_pos" in planets[key]
        ]
        aspects: list[Dict[str, Any]] = []
        for index, left_key in enumerate(keys):
            for right_key in keys[index + 1 :]:
                left = planets[left_key]
                right = planets[right_key]
                distance = cls.angular_distance(left["abs_pos"], right["abs_pos"])
                match = cls.match_major_aspect(distance)
                if not match:
                    continue
                aspects.append(
                    {
                        "planet_a": left.get("name") or left_key.title(),
                        "planet_b": right.get("name") or right_key.title(),
                        "aspect": match["aspect"],
                        "orb": match["orb"],
                        "distance": distance,
                        "abs_pos_a": left["abs_pos"],
                        "abs_pos_b": right["abs_pos"],
                    }
                )
        aspects.sort(key=lambda item: (item["orb"], item["planet_a"], item["planet_b"]))
        return aspects

    def snapshot_chart(self, birth: BirthData) -> Dict[str, Any]:
        chart = self.natal_chart(birth)
        chart["type"] = "snapshot"
        return chart


def generate_natal_chart(
    birth: BirthData, settings: Optional[ChartSettings] = None
) -> Dict[str, Any]:
    """Convenience helper to produce a normalized natal chart payload."""
    adapter = KerykeionAdapter(settings=settings)
    return adapter.natal_chart(birth)


def generate_snapshot_chart(
    birth: BirthData, settings: Optional[ChartSettings] = None
) -> Dict[str, Any]:
    """Convenience helper to produce a normalized daily snapshot payload."""
    adapter = KerykeionAdapter(settings=settings)
    return adapter.snapshot_chart(birth)
