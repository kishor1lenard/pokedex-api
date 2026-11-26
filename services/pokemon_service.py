from fastapi import HTTPException

from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_type_from_api
from repositories.pokemon_repository import get_pokemon_by_number, insert_pokemon
from schemas.pokemon import Pokemon


# Cherche le nom en français dans une liste "names" de PokéAPI
def get_french_name(names, default_name):
    for entry in names:
        if entry["language"]["name"] == "fr":
            return entry["name"]
    # pas de traduction -> on garde le nom d'origine pour ne pas planter
    return default_name


# Traduit la liste des types en français (un appel PokéAPI par type)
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

    # pré-évolution ajoutée après la Gen 1 (ex : Pichu n°172) -> on l'ignore
    if parent_number > 151:
        return None
    return parent_number


# Logique du scan : vérifications, appels à PokéAPI, normalisation, enregistrement
def scan_pokemon(number: int):
    # déjà enregistré -> pas de doublon (le sujet demande une 404)
    if get_pokemon_by_number(number) is not None:
        raise HTTPException(status_code=404, detail="Ce Pokémon est déjà dans le Pokédex")

    data = get_pokemon_from_api(number)
    if data is None:
        raise HTTPException(status_code=404, detail="Pokémon introuvable")
    species = get_species_from_api(number)
    types_fr = translate_types(data["types"])

    pokemon = Pokemon(
        number=data["id"],
        name=data["name"],
        name_fr=get_french_name(species["names"], data["name"]),
        types=types_fr,
        image_url=data["sprites"]["front_default"],
        height=data["height"] * 10,   # PokéAPI donne des décimètres -> cm
        weight=data["weight"] * 100,  # PokéAPI donne des hectogrammes -> g
        evolves_from_number=get_evolves_from_number(species),
    )
    insert_pokemon(pokemon)
    return pokemon