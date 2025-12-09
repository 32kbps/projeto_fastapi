from pydantic import BaseModel, Field
from datetime import datetime
from typing import List
import uuid

class Transacao(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    tipo: str  # "deposito" ou "saque"
    valor: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    conta_id: str

class Conta(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    nome: str
    senha: str
    saldo: float = 0.0
    transacoes: List[Transacao] = []
