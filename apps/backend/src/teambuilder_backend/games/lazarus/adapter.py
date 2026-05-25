from __future__ import annotations
from pathlib import Path
import csv
from typing import List

from teambuilder_backend.models.pokemon import Pokemon, Stats


def load_from_data_dir(data_dir: str | Path) -> List[Pokemon]:
    """Load lazarus pokemon stats from a data directory containing pokemon_stats.csv.

    CSV is semicolon-delimited with header: Name;Type1;Type2;HP;ATK;DEF;SPA;SPD;SPE;...
    """
    data_dir = Path(data_dir)
    csv_path = data_dir / "pokemon_stats.csv"
    if not csv_path.exists():
        return []

    out: List[Pokemon] = []
    id_counter = 1
    with csv_path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            try:
                name = (row.get("Name") or row.get("name") or "").strip()
                if not name:
                    # skip rows without a name
                    continue

                types = [
                    t.strip()
                    for t in ((row.get("Type1") or "") , (row.get("Type2") or ""))
                    if t and t.strip()
                ]

                stats = Stats(
                    hp=int(row.get("HP") or 0),
                    attack=int(row.get("ATK") or 0),
                    defense=int(row.get("DEF") or 0),
                    special_attack=int(row.get("SPA") or 0),
                    special_defense=int(row.get("SPD") or 0),
                    speed=int(row.get("SPE") or 0),
                )

                p = Pokemon(
                    id=id_counter,
                    name=name,
                    types=types,
                    stats=stats,
                    movepool=[],
                )
                out.append(p)
                id_counter += 1
            except Exception:
                # skip malformed rows
                continue

    return out


def load_lazarus() -> List[Pokemon]:
    """Convenience loader that finds data next to this module."""
    here = Path(__file__).parent
    data_dir = here / "data"
    return load_from_data_dir(data_dir)
