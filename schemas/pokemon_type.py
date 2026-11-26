from pydantic import BaseModel


# Modèle d'un type de Pokémon
class PokemonType(BaseModel):
    id: int
    name: str     # nom PokéAPI
    name_fr: str  # nom français