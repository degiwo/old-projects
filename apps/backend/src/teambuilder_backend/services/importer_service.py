from __future__ import annotations
from typing import List

from teambuilder_backend.games.example_game.adapter import load_example_game
from teambuilder_backend.models.pokemon import Pokemon


def load_example_game_into_pokemons() -> List[Pokemon]:
    """Return Pokemon instances from the example game's fixtures."""
    # The adapter knows how to find its fixtures relative to its module.
    return load_example_game()
