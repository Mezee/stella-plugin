from __future__ import annotations

from typing import Any

from tools.kerykeion_adapter import BirthData, ChartSettings, KerykeionAdapter

LOT_SPECS: dict[str, dict[str, str]] = {
    "fortune": {
        "label": "Lot of Fortune (Pars Fortunae)",
        "active_point": "Pars_Fortunae",
        "attr": "pars_fortunae",
    },
    "spirit": {
        "label": "Lot of Spirit (Pars Spiritus)",
        "active_point": "Pars_Spiritus",
        "attr": "pars_spiritus",
    },
    "amoris": {
        "label": "Lot of Love (Pars Amoris)",
        "active_point": "Pars_Amoris",
        "attr": "pars_amoris",
    },
    "fidei": {
        "label": "Lot of Faith (Pars Fidei)",
        "active_point": "Pars_Fidei",
        "attr": "pars_fidei",
    },
}


def compute_arabic_lots(
    birth: BirthData,
    settings: ChartSettings,
    lots: list[str],
) -> list[dict[str, Any]]:
    keys = [key.strip().lower() for key in lots if key.strip()]
    unknown = sorted({key for key in keys if key not in LOT_SPECS})
    if unknown:
        supported = ", ".join(sorted(LOT_SPECS))
        raise ValueError(f"Unknown lot key(s): {', '.join(unknown)}. Supported: {supported}.")

    active_points = [LOT_SPECS[key]["active_point"] for key in keys]
    adapter = KerykeionAdapter(settings=settings, active_points=active_points)
    subject = adapter.create_subject(birth)

    rows: list[dict[str, Any]] = []
    for key in keys:
        spec = LOT_SPECS[key]
        lot = getattr(subject, spec["attr"], None)
        if not lot:
            continue
        rows.append(
            {
                "key": key,
                "label": spec["label"],
                "sign": str(lot.sign),
                "degree": round(float(lot.position), 2),
                "house": str(lot.house),
                "abs_pos": round(float(lot.abs_pos), 2),
            }
        )
    return rows
