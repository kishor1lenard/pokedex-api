from typing import Optional

from fastapi import Header, HTTPException

TOKEN = "ENSEA2026"


# Dépendance FastAPI : vérifie l'en-tête "Authorization: Bearer ENSEA2026"
def verify_token(authorization: Optional[str] = Header(None)):
    # jeton absent ou incorrect -> 401
    if authorization != f"Bearer {TOKEN}":
        raise HTTPException(status_code=401, detail="Jeton manquant ou invalide")