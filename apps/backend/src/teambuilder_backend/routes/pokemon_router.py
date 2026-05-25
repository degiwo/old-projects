from fastapi import APIRouter, HTTPException, Query
from teambuilder_backend.models.pokemon import Pokemon, PokemonSummary
from teambuilder_backend.services.pokemon_service import (
    get_pokemon_by_id,
    get_pokemon_by_name,
    filter_pokemons,
)

router = APIRouter()


@router.get("/pokemon")
def get_pokemon(
    id: int | None = Query(None), name: str | None = Query(None)
) -> Pokemon:
    if id is None and name is None:
        raise HTTPException(
            status_code=400, detail="Provide either id or name as query parameter"
        )
    if id is not None:
        p = get_pokemon_by_id(id)
    else:
        p = get_pokemon_by_name(name)
    if p is None:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    return p


@router.get("/pokemon/search", response_model=list[PokemonSummary])
def search_pokemon(
    types: list[str] | None = Query(
        None, description="Filter by one or more types (match any)"
    ),
    min_total_stat: int | None = Query(
        None, ge=0, description="Minimum sum of all base stats"
    ),
    has_move: str | None = Query(
        None, description="Case-insensitive substring match on move name"
    ),
    split: str | None = Query(
        None,
        description="Case-insensitive substring match on first_split (where first found)",
    ),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
) -> list[Pokemon]:
    """Search pokemons by filters. Pagination is applied client-side (slice by offset/limit)."""
    results = filter_pokemons(
        types=types, min_total_stat=min_total_stat, has_move=has_move, split=split
    )
    page = results[offset : offset + limit]
    # Map to summary model to exclude movepool from search responses
    summaries = [PokemonSummary(**p.dict(exclude={"movepool"})) for p in page]
    return summaries
