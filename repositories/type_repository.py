from db.database import get_connection
from schemas.pokemon_type import PokemonType


# Cherche un type dans le cache (table pokemon_types)
# Renvoie le type s'il est déjà enregistré, sinon None
def get_type_by_name(name):
    connexion = get_connection()
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM pokemon_types WHERE name = ?", (name,))
    ligne = cursor.fetchone()

    connexion.close()

    if ligne is None:
        return None

    pokemon_type = PokemonType(
        id=ligne["id"],
        name=ligne["name"],
        name_fr=ligne["name_fr"],
    )
    return pokemon_type


# Ajoute un type traduit dans le cache
def insert_type(pokemon_type):
    connexion = get_connection()
    cursor = connexion.cursor()

    cursor.execute(
        "INSERT INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
        (pokemon_type.id, pokemon_type.name, pokemon_type.name_fr),
    )

    connexion.commit()
    connexion.close()
