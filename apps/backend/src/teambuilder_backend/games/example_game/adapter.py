from __future__ import annotations
from pathlib import Path
import csv
from typing import List

from teambuilder_backend.models.pokemon import Pokemon, Stats, Move


def load_from_fixtures(fixtures_dir: str | Path) -> List[Pokemon]:
    """Load simple CSV fixtures and return list[Pokemon].

    Expected CSV columns:
      id,name,types (pipe | separated),hp,attack,defense,special_attack,special_defense,speed,moves (semicolon ; separated)

    This is a minimal adapter example. Game-specific adapters can be more sophisticated
    and fill Move fields, abilities, learning methods, etc.
    """
    fixtures_dir = Path(fixtures_dir)
    csv_path = fixtures_dir / "pokemon.csv"
    if not csv_path.exists():
        return []

    out: List[Pokemon] = []
    with csv_path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                types = [
                    t.strip() for t in (row.get("types") or "").split("|") if t.strip()
                ]
                stats = Stats(
                    hp=int(row.get("hp") or 0),
                    attack=int(row.get("attack") or 0),
                    defense=int(row.get("defense") or 0),
                    special_attack=int(row.get("special_attack") or 0),
                    special_defense=int(row.get("special_defense") or 0),
                    speed=int(row.get("speed") or 0),
                )
                movepool: List[Move] = []
                moves_raw = row.get("moves") or ""
                for m in [x.strip() for x in moves_raw.split(";") if x.strip()]:
                    # minimal Move: only name is provided by the CSV; adapters can enrich this later
                    movepool.append(
                        Move(
                            name=m,
                            type="",
                            category="",
                            power=None,
                            accuracy=None,
                            pp=None,
                        )
                    )

                p = Pokemon(
                    id=int(row.get("id") or 0),
                    name=row.get("name") or "",
                    types=types,
                    stats=stats,
                    movepool=movepool,
                )
                out.append(p)
            except Exception:
                # skip malformed rows; adapters should log in real implementations
                continue
    return out


def load_example_game() -> List[Pokemon]:
    """Convenience loader that finds fixtures next to this file."""
    here = Path(__file__).parent
    fixtures = here / "fixtures"
    return load_from_fixtures(fixtures)
