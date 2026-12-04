import requests
from fastapi import HTTPException

from clients.pokeapi import get_pokemon_from_api, get_species_from_api, get_type_from_api
from repositories.pokemon_repository import get_pokemon_by_number, insert_pokemon
from repositories.type_repository import get_type_by_name, insert_type
from schemas.pokemon import Pokemon
from schemas.pokemon_type import PokemonType


# Cherche le nom français dans la liste "names" renvoyée par PokéAPI
# names ressemble à : [{"name": "Pikachu", "language": {"name": "fr"}}, ...]
def get_french_name(names, nom_par_defaut):
    for element in names:
        if element["language"]["name"] == "fr":
            return element["name"]

    # aucune traduction trouvée : on garde le nom d'origine pour ne pas planter
    return nom_par_defaut


# Donne le nom français d'un type, en passant par le cache SQLite (partie 12.5)
def get_type_name_fr(type_name):
    # 1. on regarde si le type est déjà dans la base
    pokemon_type = get_type_by_name(type_name)
    if pokemon_type is not None:
        # déjà connu : pas besoin d'appeler PokéAPI
        return pokemon_type.name_fr

    # 2. pas encore connu : on demande à PokéAPI
    type_data = get_type_from_api(type_name)
    nom_fr = get_french_name(type_data["names"], type_name)

    # 3. on l'enregistre dans la base pour les prochains scans
    pokemon_type = PokemonType(
        id=type_data["id"],
        name=type_data["name"],
        name_fr=nom_fr,
    )
    insert_type(pokemon_type)

    return nom_fr


# Construit la liste des types en français
# api_types ressemble à : [{"slot": 1, "type": {"name": "grass", "url": "..."}}, ...]
def translate_types(api_types):
    types_fr = []
    for element in api_types:
        nom_anglais = element["type"]["name"]
        nom_francais = get_type_name_fr(nom_anglais)
        types_fr.append(nom_francais)
    return types_fr


# Trouve le numéro du Pokémon dont il évolue (ou None)
def get_evolves_from_number(species_data):
    parent = species_data["evolves_from_species"]

    # null dans PokéAPI = pas d'évolution précédente
    if parent is None:
        return None

    # l'URL ressemble à : "https://pokeapi.co/api/v2/pokemon-species/25/"
    # en coupant au niveau des "/", l'avant-dernier morceau est le numéro
    url = parent["url"]
    morceaux = url.split("/")
    numero_parent = int(morceaux[-2])

    # pré-évolution ajoutée après la Gen 1 (ex : Pichu n°172) -> on l'ignore
    if numero_parent > 151:
        return None

    return numero_parent


# Logique du scan d'un Pokémon (partie 12)
def scan_pokemon(number):
    # 1. Si le Pokémon est déjà enregistré, pas de doublon : erreur 404
    if get_pokemon_by_number(number) is not None:
        raise HTTPException(status_code=404, detail="Ce Pokémon est déjà dans le Pokédex")

    # 2. On récupère les données sur PokéAPI
    try:
        data = get_pokemon_from_api(number)

        # numéro qui n'existe pas
        if data is None:
            raise HTTPException(status_code=404, detail="Pokémon introuvable")

        species = get_species_from_api(number)
        types_fr = translate_types(data["types"])

    except requests.exceptions.RequestException:
        # PokéAPI ne répond pas (coupure, timeout, erreur serveur...)
        raise HTTPException(status_code=503, detail="PokéAPI est indisponible")

    # 3. On normalise les données (on garde seulement ce dont on a besoin)
    nom_fr = get_french_name(species["names"], data["name"])
    image = data["sprites"]["front_default"]
    taille_cm = data["height"] * 10      # PokéAPI donne la taille en décimètres
    poids_g = data["weight"] * 100       # PokéAPI donne le poids en hectogrammes
    evolution = get_evolves_from_number(species)

    pokemon = Pokemon(
        number=data["id"],
        name=data["name"],
        name_fr=nom_fr,
        types=types_fr,
        image_url=image,
        height=taille_cm,
        weight=poids_g,
        evolves_from_number=evolution,
    )

    # 4. On enregistre la fiche dans SQLite
    insert_pokemon(pokemon)

    # 5. On renvoie la fiche enregistrée
    return pokemon
