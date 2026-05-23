from fastapi import APIRouter, HTTPException, Query
from teambuilder_backend.models.pokemon import Pokemon
from teambuilder_backend.services.pokemon_service import (
    get_pokemon_by_id,
    get_pokemon_by_name,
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
