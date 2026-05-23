from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from teambuilder_backend.routes.pokemon_router import router as pokemon_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pokemon_router)


@app.get("/")
def read_root():
    return {"message": "Hello from teambuilder-backend (src)!"}
