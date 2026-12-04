import sqlite3

# Nom du fichier de la base de données
DATABASE = "pokedex.db"


# Fonction qui ouvre une connexion à la base SQLite
# (on l'appelle à chaque fois qu'on a besoin de lire ou d'écrire dans la base)
def get_connection():
    connexion = sqlite3.connect(DATABASE)

    # Avec Row, on peut lire une colonne avec son nom : ligne["name"]
    # (sinon on aurait un tuple et il faudrait écrire ligne[1])
    connexion.row_factory = sqlite3.Row

    return connexion
