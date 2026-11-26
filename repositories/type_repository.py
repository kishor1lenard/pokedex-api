from db.database import get_connection
from schemas.pokemon_type import PokemonType


# Renvoie le type s'il est déjà dans le cache, sinon None
def get_type_by_name(name: str):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM pokemon_types WHERE name = ?", (name,))
    row = cursor.fetchone()
    connection.close()

    if row is None:
        return None
    return PokemonType(id=row["id"], name=row["name"], name_fr=row["name_fr"])


# Ajoute un type traduit dans le cache
def insert_type(pokemon_type: PokemonType):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO pokemon_types (id, name, name_fr) VALUES (?, ?, ?)",
        (pokemon_type.id, pokemon_type.name, pokemon_type.name_fr),
    )
    connection.commit()
    connection.close()