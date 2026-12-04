# Pokédex - API REST

TP de Développement Web (ENSEA 2026/2027), réalisé en binôme.

API en Python (FastAPI) qui sert de backend à un Pokédex de la première génération (151 Pokémon).
Les Pokémon sont récupérés sur [PokéAPI](https://pokeapi.co/) un par un, quand on les scanne,
puis enregistrés dans une base SQLite.

## Installation

```
python -m venv .venv
.venv\Scripts\activate          (Windows)
source .venv/bin/activate       (Mac / Linux)
pip install -r requirements.txt
python create_database.py
```

## Lancer l'API

```
fastapi dev main.py
```

Documentation : http://127.0.0.1:8000/docs

Ensuite ouvrir `pokedex.html` (pages fournies par le prof, pas dans ce dépôt).

## Routes

| Route | Rôle |
|---|---|
| `GET /health` | vérifier que le serveur marche |
| `GET /pokemons` | liste des Pokémon enregistrés |
| `GET /pokemons/{number}` | fiche d'un Pokémon (404 s'il n'est pas encore scanné) |
| `GET /pokemons/{number}/scan` | récupère le Pokémon sur PokéAPI et l'enregistre (jeton obligatoire : `Authorization: Bearer ENSEA2026`) |

## Organisation du code

| Dossier | Rôle |
|---|---|
| `main.py` | création de l'application et des routes |
| `schemas/` | modèles Pydantic |
| `db/` | connexion à SQLite |
| `repositories/` | requêtes SQL |
| `clients/` | appels à PokéAPI |
| `services/` | logique métier (le scan) |
| `core/` | sécurité (jeton Bearer) |

## Travailler à deux avec les branches

- `main` : la version qui marche (celle qu'on rend). On ne code pas directement dessus.
- une branche par partie du TP :
  - `partie-18-stats`
  - `partie-19-recherche`
  - `partie-20-evolutions`
  - `partie-21-attaques`
  - `partie-22-balls`

Pour travailler sur une partie :

```
git checkout main
git pull                              # récupérer la dernière version
git checkout partie-18-stats          # aller sur la branche de la partie
git pull                              # récupérer ce que l'autre a déjà poussé
... on code ...
git add .
git commit -m "Partie 18 : route /stats"
git push
```

Quand la partie est finie et testée, on la fusionne dans `main` :
sur GitHub, onglet **Pull requests** > **New pull request** > base `main` <- `partie-18-stats`,
puis l'autre membre du binôme relit et clique sur **Merge**.
