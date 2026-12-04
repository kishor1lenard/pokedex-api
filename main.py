from typing import List

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from core.security import verify_token
from repositories.pokemon_repository import get_all_pokemons, get_pokemon_by_number
from schemas.pokemon import Pokemon
from services.pokemon_service import scan_pokemon


app = FastAPI()

# CORS (partie 16) : autorise les pages HTML, ouvertes à une autre adresse,
# à appeler notre API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Route de test pour vérifier que le serveur marche (partie 3)
@app.get("/health")
def health():
    return {"status": "ok"}


# Liste des Pokémon déjà enregistrés dans SQLite (partie 14)
# On ne contacte pas PokéAPI ici
@app.get("/pokemons", response_model=List[Pokemon])
def list_pokemons():
    pokemons = get_all_pokemons()
    return pokemons


# Fiche d'un Pokémon, lue uniquement dans SQLite (partie 13)
@app.get("/pokemons/{number}", response_model=Pokemon)
def get_pokemon(number: int):
    pokemon = get_pokemon_by_number(number)

    # pas dans la base -> 404
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokémon pas encore découvert")

    return pokemon


# Scan d'un Pokémon (parties 10, 12 et 15)
# dependencies=[Depends(verify_token)] : le jeton est vérifié avant d'entrer ici
@app.get("/pokemons/{number}/scan", response_model=Pokemon, dependencies=[Depends(verify_token)])
def scan(number: int):
    pokemon = scan_pokemon(number)
    return pokemon
