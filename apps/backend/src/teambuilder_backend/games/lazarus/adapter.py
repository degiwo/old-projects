from __future__ import annotations
from pathlib import Path
import csv
import re
from typing import List

from teambuilder_backend.models.pokemon import Pokemon, Stats, Move


def load_movepool_from_data_dir(data_dir: str | Path) -> dict:
    """Parse movepool_level.csv and return mapping name -> list[Move].

    Only move names are preserved; learning metadata (level/Evo) is ignored per plan.
    """
    data_dir = Path(data_dir)
    csv_path = data_dir / "movepool_level.csv"
    if not csv_path.exists():
        return {}

    out: dict = {}
    with csv_path.open(encoding="utf-8") as f:
        movepool_reader = csv.DictReader(f, delimiter=";")
        # Expecting header: Name;Move 1;Move 2;...;Move 26 (some may be empty)
        for row in movepool_reader:
            try:
                name = (row.get("Name") or row.get("name") or "").strip()
                if not name:
                    continue

                # Initialize containers for this pokemon if needed
                if name not in out:
                    out[name] = []
                    _seen: set[str] = set()
                else:
                    _seen = {m.name for m in out[name]}

                # Collect up to 26 move columns, accept variants like 'Move 1' or 'Move1'
                for i in range(1, 27):
                    move_val = None
                    for key in (f"Move {i}", f"Move{i}", f"move {i}", f"move{i}", f"MOVE {i}"):
                        v = (row.get(key) or "").strip()
                        if v:
                            move_val = v
                            break
                    if not move_val:
                        continue

                    # normalize whitespace
                    mname = " ".join(move_val.split())
                    if mname in _seen:
                        continue
                    _seen.add(mname)
                    out[name].append(
                        Move(
                            name=mname,
                            type="",
                            category="",
                            power=None,
                            accuracy=None,
                            pp=None,
                        )
                    )
            except Exception:
                # skip malformed rows
                continue
    return out


def load_from_data_dir(data_dir: str | Path) -> List[Pokemon]:
    """Load lazarus pokemon stats from a data directory containing pokemon_stats.csv.

    CSV is semicolon-delimited with header: Name;Type1;Type2;HP;ATK;DEF;SPA;SPD;SPE;...
    """
    data_dir = Path(data_dir)
    csv_path = data_dir / "pokemon_stats.csv"
    if not csv_path.exists():
        return []

    movepools = load_movepool_from_data_dir(data_dir)
    # parse pokemon_location.csv to get earliest Split per pokemon (first occurrence wins)
    split_map: dict[str, str] = {}
    loc_csv = data_dir / "pokemon_location.csv"
    if loc_csv.exists():
        with loc_csv.open(encoding="utf-8") as f:
            loc_reader = csv.DictReader(f, delimiter=";")
            for row in loc_reader:
                try:
                    pname = (row.get("Pokemon") or row.get("pokemon") or "").strip()
                    split = (row.get("Split") or "").strip()
                    if not pname:
                        continue
                    if pname not in split_map and split:
                        split_map[pname] = split
                except Exception:
                    continue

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

                move = Move(
                    name="Tackle",
                    type="Normal",
                    category="Physical",
                    power=40,
                    accuracy=100,
                    pp=35,
                )
                p = Pokemon(
                    id=id_counter,
                    name=name,
                    types=types,
                    stats=stats,
                    movepool=movepools.get(name, []),
                    first_split=split_map.get(name)
                )
                out.append(p)
                id_counter += 1
            except Exception as e:
                print(e)
                raise

    return out


def load_lazarus() -> List[Pokemon]:
    """Convenience loader that finds data next to this module."""
    here = Path(__file__).parent
    data_dir = here / "data"
    return load_from_data_dir(data_dir)
