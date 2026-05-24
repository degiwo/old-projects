from __future__ import annotations

# This module is imported at FastAPI startup to attempt loading example-game fixtures
# into the in-memory pokemon list used by the demo service. It intentionally swallows
# exceptions to avoid crashing the app when fixtures are missing.

from teambuilder_backend.services.importer_service import (
    load_example_game_into_pokemons,
)
from teambuilder_backend.services import pokemon_service


try:
    pokemons = load_example_game_into_pokemons()
    if pokemons:
        # extend the in-memory list used by the demo service
        pokemon_service._POKEMONS.extend(pokemons)
except Exception:
    # keep startup robust in case adapter/fixtures are absent or malformed
    pass
