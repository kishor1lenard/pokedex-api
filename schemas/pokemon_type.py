from pydantic import BaseModel


# Modèle d'un type de Pokémon (utilisé pour le cache des traductions)
class PokemonType(BaseModel):
    id: int          # identifiant du type dans PokéAPI
    name: str        # nom anglais, ex : "fire"
    name_fr: str     # nom français, ex : "Feu"
