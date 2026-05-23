from pydantic import BaseModel


class Pokemon(BaseModel):
    id: int
    name: str
    types: list[str] = []
