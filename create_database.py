import sqlite3

# On ouvre (ou on crée) le fichier de la base
connection = sqlite3.connect("pokedex.db")
cursor = connection.cursor()

# Table des Pokémon (partie 6)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS pokemon (
        number INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        name_fr TEXT NOT NULL,
        types TEXT NOT NULL,
        image_url TEXT NOT NULL,
        height INTEGER NOT NULL,
        weight INTEGER NOT NULL,
        evolves_from_number INTEGER
    )
""")

# Table des types traduits, qui sert de cache (partie 12.5)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS pokemon_types (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        name_fr TEXT NOT NULL
    )
""")

# On enregistre les changements puis on ferme
connection.commit()
connection.close()

print("Base de données créée avec succès.")
