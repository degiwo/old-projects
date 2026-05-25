from pydantic import BaseModel


class Stats(BaseModel):
    hp: int
    attack: int
    defense: int
    special_attack: int
    special_defense: int
    speed: int


class Move(BaseModel):
    name: str
    type: str
    category: str
    power: int | None = None
    accuracy: int | None = None
    pp: int | None = None


class Pokemon(BaseModel):
    id: int
    name: str
    types: list[str] = []
    stats: Stats
    movepool: list[Move] = []
    first_split: str | None = None


class PokemonSummary(BaseModel):
    """Lightweight view of a Pokemon used for search results.

    Excludes movepool to reduce payload size.
    """

    id: int
    name: str
    types: list[str] = []
    stats: Stats
    first_split: str | None = None
