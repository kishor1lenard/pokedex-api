import requests

# Adresse de base de PokéAPI
BASE_URL = "https://pokeapi.co/api/v2"


# Envoie une requête GET à PokéAPI et renvoie la réponse
def send_request(url):
    # Sur le réseau de l'école, le proxy coupe parfois la première connexion.
    # Donc on fait jusqu'à 3 essais avant d'abandonner.
    nb_essais = 0
    while nb_essais < 2:
        try:
            response = requests.get(url, timeout=10)
            return response
        except requests.exceptions.ConnectionError:
            print("Connexion à PokéAPI coupée, on réessaie...")
            nb_essais = nb_essais + 1

    # 3e et dernier essai : si ça rate encore, l'erreur remonte jusqu'au service
    response = requests.get(url, timeout=10)
    return response


# Récupère les informations principales d'un Pokémon
# ex : https://pokeapi.co/api/v2/pokemon/25
def get_pokemon_from_api(number):
    url = BASE_URL + "/pokemon/" + str(number)
    response = send_request(url)

    # 404 = ce numéro de Pokémon n'existe pas
    if response.status_code == 404:
        return None

    # autre erreur (500, 503...) = PokéAPI a un problème
    # raise_for_status() déclenche une erreur si le code n'est pas un succès
    response.raise_for_status()

    # on renvoie le contenu de la réponse transformé en dictionnaire Python
    return response.json()


# Récupère l'espèce d'un Pokémon (pour le nom français et l'évolution)
# ex : https://pokeapi.co/api/v2/pokemon-species/25
def get_species_from_api(number):
    url = BASE_URL + "/pokemon-species/" + str(number)
    response = send_request(url)
    response.raise_for_status()
    return response.json()


# Récupère un type (pour avoir sa traduction en français)
# ex : https://pokeapi.co/api/v2/type/electric
def get_type_from_api(type_name):
    url = BASE_URL + "/type/" + type_name
    response = send_request(url)
    response.raise_for_status()
    return response.json()
