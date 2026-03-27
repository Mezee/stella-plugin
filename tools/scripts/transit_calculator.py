#!/usr/bin/env python3
"""
Simplified Transit Calculator for Astrological Timing
Calculate transiting planet positions to natal chart for predictive analysis.
"""

import argparse
import json
from kerykeion import AstrologicalSubjectFactory
from datetime import datetime

DEFAULT_ACTIVE_POINTS = [
    "Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn",
    "Uranus", "Neptune", "Pluto", "True_North_Lunar_Node"
]

def get_aspect(deg_diff):
    """Return aspect type based on degree difference."""
    diff = abs(deg_diff)
    if diff > 180:
        diff = 360 - diff
    
    if diff <= 2:
        return ("conjunction", diff)
    elif 178 <= diff <= 182:
        return ("opposition", diff)
    elif 88 <= diff <= 92:
        return ("square", diff)
    elif 118 <= diff <= 122:
        return ("trine", diff)
    return (None, diff)

def calculate_transits(natal_subject, transit_date):
    """Calculate transits to natal chart for given date."""
    date_parts = transit_date.split("-")
    
    # Create transit subject for target date
    transit_subject = AstrologicalSubjectFactory.from_birth_data(
        name="Transit",
        year=int(date_parts[0]),
        month=int(date_parts[1]),
        day=int(date_parts[2]),
        hour=12,
        minute=0,
        lng=natal_subject.lng,
        lat=natal_subject.lat,
        tz_str=natal_subject.tz_str,
        online=False,
        active_points=DEFAULT_ACTIVE_POINTS,
    )
    
    # Get transiting planet positions
    transit_planets = {
        "Sun": transit_subject.sun,
        "Moon": transit_subject.moon,
        "Mercury": transit_subject.mercury,
        "Venus": transit_subject.venus,
        "Mars": transit_subject.mars,
        "Jupiter": transit_subject.jupiter,
        "Saturn": transit_subject.saturn,
        "Uranus": transit_subject.uranus,
        "Neptune": transit_subject.neptune,
        "Pluto": transit_subject.pluto,
    }
    
    # Get natal planet positions
    natal_planets = {
        "Sun": natal_subject.sun,
        "Moon": natal_subject.moon,
        "Mercury": natal_subject.mercury,
        "Venus": natal_subject.venus,
        "Mars": natal_subject.mars,
        "Jupiter": natal_subject.jupiter,
        "Saturn": natal_subject.saturn,
        "Uranus": natal_subject.uranus,
        "Neptune": natal_subject.neptune,
        "Pluto": natal_subject.pluto,
        "ASC": natal_subject.first_house,
        "MC": natal_subject.tenth_house,
    }
    
    # Calculate aspects (focus on war-related: Mars, Saturn, Pluto, Uranus)
    aspects = []
    war_planets = ["Mars", "Saturn", "Pluto", "Uranus"]
    
    for t_name in war_planets:
        if t_name not in transit_planets:
            continue
        t_planet = transit_planets[t_name]
        t_pos = t_planet.abs_pos
        
        for n_name, n_planet in natal_planets.items():
            n_pos = n_planet.abs_pos
            
            diff = t_pos - n_pos
            aspect, orb = get_aspect(diff)
            
            if aspect:
                aspects.append({
                    "transiting_planet": t_name,
                    "natal_point": n_name,
                    "aspect": aspect,
                    "orb": round(orb, 2),
                    "transiting_sign": t_planet.sign,
                    "transiting_degree": round(t_planet.position, 2),
                    "natal_sign": n_planet.sign,
                    "natal_degree": round(n_planet.position, 2),
                })
    
    # Calculate transiting planet sign info
    transit_positions = {
        name: {"sign": p.sign, "degree": round(p.position, 2), "abs_pos": round(p.abs_pos, 2)}
        for name, p in transit_planets.items()
    }
    
    return {
        "transit_date": transit_date,
        "transit_positions": transit_positions,
        "war_aspects": aspects,
        "summary": {
            "mars_sign": transit_planets["Mars"].sign,
            "mars_degree": round(transit_planets["Mars"].position, 2),
            "saturn_sign": transit_planets["Saturn"].sign,
            "saturn_degree": round(transit_planets["Saturn"].position, 2),
            "pluto_sign": transit_planets["Pluto"].sign,
            "uranus_sign": transit_planets["Uranus"].sign,
        }
    }

def main():
    parser = argparse.ArgumentParser(description="Calculate transits to natal chart")
    parser.add_argument("--name", required=True, help="Natal chart name")
    parser.add_argument("--date", required=True, help="Natal birth date (YYYY-MM-DD)")
    parser.add_argument("--time", required=True, help="Natal birth time (HH:MM)")
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lng", type=float, required=True, help="Longitude")
    parser.add_argument("--tz", required=True, help="Timezone")
    parser.add_argument("--transit-date", required=True, help="Transit date to analyze (YYYY-MM-DD)")
    
    args = parser.parse_args()
    
    # Create natal subject
    date_parts = args.date.split("-")
    time_parts = args.time.split(":")
    
    natal_subject = AstrologicalSubjectFactory.from_birth_data(
        name=args.name,
        year=int(date_parts[0]),
        month=int(date_parts[1]),
        day=int(date_parts[2]),
        hour=int(time_parts[0]),
        minute=int(time_parts[1]),
        lng=args.lng,
        lat=args.lat,
        tz_str=args.tz,
        online=False,
        active_points=DEFAULT_ACTIVE_POINTS,
    )
    
    # Store natal subject data needed for transit calculation
    natal_subject.lng = args.lng
    natal_subject.lat = args.lat
    natal_subject.tz_str = args.tz
    
    # Calculate transits
    result = calculate_transits(natal_subject, args.transit_date)
    result["natal_chart"] = {
        "name": args.name,
        "birth_date": args.date,
        "sun": {"sign": natal_subject.sun.sign, "degree": round(natal_subject.sun.position, 2)},
        "moon": {"sign": natal_subject.moon.sign, "degree": round(natal_subject.moon.position, 2)},
        "mars": {"sign": natal_subject.mars.sign, "degree": round(natal_subject.mars.position, 2)},
        "asc": natal_subject.first_house.sign,
        "mc": natal_subject.tenth_house.sign,
    }
    
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
