import requests

BASE_URL = "https://pokeapi.co/api/v2"


# Récupère les infos d'un Pokémon sur PokéAPI
def get_pokemon_from_api(number: int):
    url = f"{BASE_URL}/pokemon/{number}"
    response = requests.get(url, timeout=10)

    if response.status_code == 404:
        return None
    response.raise_for_status()

    return response.json()


# nom français + évolution précédente
def get_species_from_api(number: int):
    url = f"{BASE_URL}/pokemon-species/{number}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


# Récupère un type pour avoir sa traduction
def get_type_from_api(type_name: str):
    url = f"{BASE_URL}/type/{type_name}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
