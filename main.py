import requests
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from schemas.pokemon import Pokemon
from services.pokemon_service import scan_pokemon
from core.security import verify_token
from repositories.pokemon_repository import get_pokemon_by_number


app = FastAPI()

# CORS : autorise les pages HTML (autre adresse) à appeler l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Route de test pour vérifier que le serveur tourne
@app.get("/health")
def health():
    return {"status": "ok"}


# Version 1 : on interroge PokéAPI directement à chaque consultation
@app.get("/pokemons/{number}")
def get_pokemon(number: int):
    url = f"https://pokeapi.co/api/v2/pokemon/{number}"
    response = requests.get(url, timeout=10)

    # Numéro inconnu (ou autre problème) -> 404
    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Pokémon introuvable")

    data = response.json()
    # On ne garde que les champs utiles
    return {
        "number": data["id"],
        "name": data["name"],
        "height": data["height"],
        "weight": data["weight"],  
    }



# Scan protégé par le jeton Bearer (vérifié par la dépendance verify_token)
@app.get("/pokemons/{number}/scan", response_model=Pokemon, dependencies=[Depends(verify_token)])
def scan(number: int):
    return scan_pokemon(number)

    pokemon = Pokemon(
        number=data["id"],
        name=data["name"],
        name_fr=get_french_name(species["names"], data["name"]),
        types=translate_types(data["types"]),
        image_url=data["sprites"]["front_default"],
        height=data["height"] * 10,   # PokéAPI donne des décimètres -> en cm
        weight=data["weight"] * 100,  # PokéAPI donne des hectogrammes -> en grammes
        evolves_from_number=get_evolves_from_number(species),
    )
    insert_pokemon(pokemon)
    return pokemon