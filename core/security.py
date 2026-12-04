from fastapi import Header, HTTPException

# Jeton attendu pour avoir le droit de scanner
TOKEN = "ENSEA2026"


# Dépendance FastAPI qui vérifie le jeton Bearer
# Le client doit envoyer l'en-tête :  Authorization: Bearer ENSEA2026
def verify_token(authorization: str = Header(None)):
    # Header(None) : si l'en-tête est absent, authorization vaut None
    if authorization != "Bearer " + TOKEN:
        # jeton absent ou incorrect -> 401 Unauthorized
        raise HTTPException(status_code=401, detail="Jeton manquant ou invalide")
