from teambuilder_backend.models.pokemon import Pokemon

_POKEMONS = [
    Pokemon(id=1, name="Bulbasaur", types=["Grass", "Poison"]),
    Pokemon(id=4, name="Charmander", types=["Fire"]),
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
