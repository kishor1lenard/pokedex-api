import json

from db.database import get_connection
from schemas.pokemon import Pokemon


# Transforme une ligne de la table pokemon en objet Pokemon
def row_to_pokemon(ligne):
    # dans la base, les types sont stockés en texte JSON : '["Plante", "Poison"]'
    # json.loads() retransforme ce texte en liste Python
    types = json.loads(ligne["types"])

    pokemon = Pokemon(
        number=ligne["number"],
        name=ligne["name"],
        name_fr=ligne["name_fr"],
        types=types,
        image_url=ligne["image_url"],
        height=ligne["height"],
        weight=ligne["weight"],
        evolves_from_number=ligne["evolves_from_number"],
    )
    return pokemon



# Cherche un Pokémon par son numéro
# Renvoie le Pokémon s'il est dans la base, sinon None
def get_pokemon_by_number(number):
    connexion = get_connection()
    cursor = connexion.cursor()

    # le ? évite les injections SQL
    # (number,) avec une virgule = un tuple qui contient une seule valeur
    cursor.execute("SELECT * FROM pokemon WHERE number = ?", (number,))
    ligne = cursor.fetchone()

    connexion.close()

    if ligne is None:
        return None

    return row_to_pokemon(ligne)


# Renvoie la liste de tous les Pokémon enregistrés, triés par numéro
def get_all_pokemons():
    connexion = get_connection()
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM pokemon ORDER BY number")
    lignes = cursor.fetchall()

    connexion.close()

    # on transforme chaque ligne en Pokemon
    pokemons = []
    for ligne in lignes:
        pokemons.append(row_to_pokemon(ligne))

    return pokemons


# Enregistre un nouveau Pokémon dans la base
def insert_pokemon(pokemon):
    # SQLite ne sait pas stocker une liste, donc on la transforme en texte JSON
    # ensure_ascii=False pour garder les accents : "Électrik" et pas "Électrik"
    types_texte = json.dumps(pokemon.types, ensure_ascii=False)

    connexion = get_connection()
    cursor = connexion.cursor()

    cursor.execute(
        """
        INSERT INTO pokemon (number, name, name_fr, types, image_url, height, weight, evolves_from_number)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            pokemon.number,
            pokemon.name,
            pokemon.name_fr,
            types_texte,
            pokemon.image_url,
            pokemon.height,
            pokemon.weight,
            pokemon.evolves_from_number,
        ),
    )

    # commit = on enregistre vraiment la modification dans le fichier .db
    connexion.commit()
    connexion.close()
