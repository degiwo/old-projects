from __future__ import annotations

# This module is imported at FastAPI startup to attempt loading lazarus data
# into the in-memory pokemon list used by the demo service. Exceptions are
# swallowed to avoid crashing the app when data is missing or malformed.

from teambuilder_backend.services.importer_service import (
    load_lazarus_into_pokemons,
)
from teambuilder_backend.services import pokemon_service


try:
    pokemons = load_lazarus_into_pokemons()
    if pokemons:
        # extend the in-memory list used by the demo service
        pokemon_service._POKEMONS.extend(pokemons)
except Exception:
    # keep startup robust in case adapter/data are absent or malformed
    pass
