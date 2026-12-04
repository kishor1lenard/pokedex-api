from typing import List, Optional

from pydantic import BaseModel


# Modèle d'une fiche Pokémon (c'est ce que l'API renvoie)
class Pokemon(BaseModel):
    number: int          # numéro du Pokédex
    name: str            # nom anglais donné par PokéAPI
    name_fr: str         # nom en français
    types: List[str]     # liste des types en français, ex : ["Plante", "Poison"]
    image_url: str       # lien vers l'image du Pokémon
    height: int          # taille en centimètres
    weight: int          # poids en grammes

    # numéro du Pokémon dont il évolue
    # None (= null en JSON) s'il n'a pas d'évolution précédente
    evolves_from_number: Optional[int] = None
