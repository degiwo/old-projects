from teambuilder_backend.models.pokemon import Pokemon, Stats, Move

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
