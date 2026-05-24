from teambuilder_backend.models.pokemon import Pokemon, Stats, Move
from typing import Iterable

_POKEMONS = [
    Pokemon(
        id=1,
        name="Bulbasaur",
        types=["Grass", "Poison"],
        stats=Stats(
            hp=45,
            attack=49,
            defense=49,
            special_attack=65,
            special_defense=65,
            speed=45,
        ),
        movepool=[
            Move(
                name="Tackle",
                type="Normal",
                category="Physical",
                power=40,
                accuracy=100,
                pp=35,
            ),
            Move(
                name="Vine Whip",
                type="Grass",
                category="Physical",
                power=45,
                accuracy=100,
                pp=25,
            ),
        ],
    ),
    Pokemon(
        id=4,
        name="Charmander",
        types=["Fire"],
        stats=Stats(
            hp=39,
            attack=52,
            defense=43,
            special_attack=60,
            special_defense=50,
            speed=65,
        ),
        movepool=[
            Move(
                name="Scratch",
                type="Normal",
                category="Physical",
                power=40,
                accuracy=100,
                pp=35,
            ),
            Move(
                name="Ember",
                type="Fire",
                category="Special",
                power=40,
                accuracy=100,
                pp=25,
            ),
        ],
    ),
]


def list_pokemons() -> list[Pokemon]:
    return _POKEMONS


def get_pokemon_by_id(pokemon_id: int) -> Pokemon | None:
    for p in _POKEMONS:
        if p.id == pokemon_id:
            return p
    return None


def get_pokemon_by_name(name: str) -> Pokemon | None:
    for p in _POKEMONS:
        if p.name.lower() == name.lower():
            return p
    return None


def _total_base_stats(pokemon: Pokemon) -> int:
    s = pokemon.stats
    return s.hp + s.attack + s.defense + s.special_attack + s.special_defense + s.speed


def _matches_types(pokemon: Pokemon, requested: Iterable[str]) -> bool:
    if not requested:
        return True
    req = {t.lower() for t in requested}
    ptypes = {t.lower() for t in pokemon.types}
    # match any (OR)
    return bool(ptypes & req)


def _has_move_substring(pokemon: Pokemon, substring: str) -> bool:
    if not substring:
        return True
    needle = substring.lower()
    for m in pokemon.movepool:
        if needle in (m.name or "").lower():
            return True
    return False


def filter_pokemons(
    types: list[str] | None = None,
    min_total_stat: int | None = None,
    has_move: str | None = None,
) -> list[Pokemon]:
    """Filter pokemons by the provided criteria.

    Semantics (MVP):
    - types: list of type names, match any (OR)
    - min_total_stat: sum of all base stats >= value
    - has_move: case-insensitive substring match on move name
    """
    out: list[Pokemon] = []
    for p in _POKEMONS:
        if not _matches_types(p, types):
            continue
        if min_total_stat is not None:
            if _total_base_stats(p) < min_total_stat:
                continue
        if has_move is not None and has_move.strip() != "":
            if not _has_move_substring(p, has_move):
                continue
        out.append(p)
    return out
