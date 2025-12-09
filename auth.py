from datetime import datetime, timedelta
from typing import Optional
import jwt

SECRET_KEY = "minha_chave_secreta"
ALGORITHM = "HS256"

def criar_token(conta_id: str, expiracao_minutos: int = 60):
    payload = {
        "sub": conta_id,
        "exp": datetime.utcnow() + timedelta(minutes=expiracao_minutos)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verificar_token(token: str) -> Optional[str]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
