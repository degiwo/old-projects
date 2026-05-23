from fastapi import FastAPI
from teambuilder_backend.routes.pokemon_router import router as pokemon_router

app = FastAPI()

app.include_router(pokemon_router)

@app.get("/")
def read_root():
    return {"message": "Hello from teambuilder-backend (src)!"}
