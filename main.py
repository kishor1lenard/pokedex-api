import requests
from fastapi import FastAPI, HTTPException
from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_type_from_api
from schemas.pokemon import Pokemon
from repositories.pokemon_repository import get_pokemon_by_number, insert_pokemon


app = FastAPI()


# Cherche le nom en français dans une liste "names" de PokéAPI
def get_french_name(names, default_name):
    for entry in names:
        if entry["language"]["name"] == "fr":
            return entry["name"]
    # pas de traduction -> on garde le nom d'origine pour ne pas planter
    return default_name

# Traduit la liste des types en français
def translate_types(api_types):
    types_fr = []
    for entry in api_types:
        type_name = entry["type"]["name"]
        type_data = get_type_from_api(type_name)
        types_fr.append(get_french_name(type_data["names"], type_name))
    return types_fr


# Numéro du Pokémon dont il évolue, ou None
def get_evolves_from_number(species_data):
    parent = species_data["evolves_from_species"]
    if parent is None:
        return None

    # l'URL finit par le numéro : .../pokemon-species/25/ -> 25
    parent_number = int(parent["url"].rstrip("/").split("/")[-1])

    # pré-évolution ajoutée après la Gen 1 -> on l'ignore
    if parent_number > 151:
        return None
    return parent_number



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



# Scan : récupère UN Pokémon sur PokéAPI et l'enregistre dans SQLite
@app.get("/pokemons/{number}/scan", response_model=Pokemon)
def scan(number: int):
    data = get_pokemon_from_api(number)
    if data is None:
        species = get_species_from_api(number)
        raise HTTPException(status_code=404, detail="Pokémon introuvable")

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