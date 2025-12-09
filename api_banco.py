from fastapi import FastAPI, HTTPException, Depends, Header
from models import Conta, Transacao
from auth import criar_token, verificar_token
from pydantic import BaseModel
from typing import Optional, List
import asyncio

app = FastAPI(title="API Bancária Assíncrona com JWT")

# "Banco de dados" em memória
contas_db = {}

# --------------------
# MODELOS PARA REQUEST
# --------------------
class CriarContaRequest(BaseModel):
    nome: str
    senha: str

class OperacaoRequest(BaseModel):
    valor: float

# --------------------
# DEPENDÊNCIA JWT
# --------------------
async def autenticar(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Token inválido")
    token = authorization.split(" ")[1]
    conta_id = verificar_token(token)
    if not conta_id or conta_id not in contas_db:
        raise HTTPException(401, "Token inválido ou expirado")
    return contas_db[conta_id]

# --------------------
# ROTAS
# --------------------

# Criar conta e gerar token
@app.post("/contas")
async def criar_conta(req: CriarContaRequest):
    await asyncio.sleep(0.1)
    conta = Conta(nome=req.nome, senha=req.senha)
    contas_db[conta.id] = conta
    token = criar_token(conta.id)
    return {"id": conta.id, "token": token}

# Login para gerar token
@app.post("/login")
async def login(req: CriarContaRequest):
    await asyncio.sleep(0.1)
    for conta in contas_db.values():
        if conta.nome == req.nome and conta.senha == req.senha:
            token = criar_token(conta.id)
            return {"id": conta.id, "token": token}
    raise HTTPException(401, "Usuário ou senha inválidos")

# Deposito
@app.post("/contas/deposito")
async def depositar(req: OperacaoRequest, conta: Conta = Depends(autenticar)):
    await asyncio.sleep(0.1)
    if req.valor <= 0:
        raise HTTPException(400, "Valor inválido")
    conta.saldo += req.valor
    transacao = Transacao(tipo="deposito", valor=req.valor, conta_id=conta.id)
    conta.transacoes.append(transacao)
    return {"saldo": conta.saldo, "transacao": transacao}

# Saque
@app.post("/contas/saque")
async def sacar(req: OperacaoRequest, conta: Conta = Depends(autenticar)):
    await asyncio.sleep(0.1)
    if req.valor <= 0:
        raise HTTPException(400, "Valor inválido")
    if conta.saldo < req.valor:
        raise HTTPException(400, "Saldo insuficiente")
    conta.saldo -= req.valor
    transacao = Transacao(tipo="saque", valor=req.valor, conta_id=conta.id)
    conta.transacoes.append(transacao)
    return {"saldo": conta.saldo, "transacao": transacao}

# Extrato
@app.get("/contas/extrato", response_model=List[Transacao])
async def extrato(conta: Conta = Depends(autenticar)):
    await asyncio.sleep(0.1)
    return conta.transacoes
