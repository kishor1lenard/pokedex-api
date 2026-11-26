import requests
from fastapi import FastAPI, HTTPException
from schemas.pokemon import Pokemon
from services.pokemon_service import scan_pokemon


app = FastAPI()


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



# Scan : toute la logique est dans le service
@app.get("/pokemons/{number}/scan", response_model=Pokemon)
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