from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db, criar_tabelas
from app.schemas import (
    ContaCreate, ContaResponse, ContaComTransacoes,
    DepositoRequest, SaqueRequest, TransacaoResponse,
    SaldoResponse, OperacaoResponse
)
from app.controllers import contas_controller, transacoes_controller


# Cria a aplicação FastAPI
app = FastAPI(
    title="API de Controle Bancário",
    description="API para simulação de operações bancárias com POO + FastAPI",
    version="1.0.0"
)


# Evento de inicialização - cria as tabelas
@app.on_event("startup")
def startup_event():
    """Cria as tabelas no banco de dados ao iniciar a aplicação"""
    criar_tabelas()


# ==================== ENDPOINTS DE CONTAS ====================

@app.post("/contas/", response_model=ContaResponse, status_code=status.HTTP_201_CREATED,
          tags=["Contas"], summary="Criar nova conta")
def criar_conta(conta: ContaCreate, db: Session = Depends(get_db)):
    """
    Cria uma nova conta bancária.
    
    - **titular**: Nome do titular da conta (mínimo 3 caracteres)
    - **tipo**: Tipo da conta ('corrente' ou 'poupanca')
    - **saldo_inicial**: Saldo inicial (opcional, padrão 0.0)
    """
    try:
        db_conta = contas_controller.criar_conta(
            db=db,
            titular=conta.titular,
            tipo=conta.tipo,
            saldo_inicial=conta.saldo_inicial
        )
        return db_conta
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/contas/", response_model=List[ContaResponse], tags=["Contas"],
         summary="Listar todas as contas")
def listar_contas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Lista todas as contas cadastradas.
    
    - **skip**: Número de registros a pular (paginação)
    - **limit**: Número máximo de registros a retornar
    """
    contas = contas_controller.listar_contas(db, skip=skip, limit=limit)
    return contas


@app.get("/contas/{conta_id}", response_model=SaldoResponse, tags=["Contas"],
         summary="Consultar saldo")
def consultar_saldo(conta_id: int, db: Session = Depends(get_db)):
    """
    Consulta o saldo de uma conta específica.
    Também retorna a previsão de rendimento do próximo mês.
    
    - **conta_id**: ID da conta
    """
    db_conta = contas_controller.buscar_conta(db, conta_id)
    
    if db_conta is None:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    # Calcula o rendimento usando polimorfismo
    rendimento = contas_controller.calcular_rendimento(db, conta_id)
    
    return SaldoResponse(
        conta_id=db_conta.id,
        titular=db_conta.titular,
        tipo=db_conta.tipo,
        saldo=db_conta.saldo,
        rendimento_proximo_mes=rendimento
    )


@app.post("/contas/{conta_id}/depositar", response_model=OperacaoResponse,
          tags=["Operações"], summary="Realizar depósito")
def depositar(conta_id: int, deposito: DepositoRequest, db: Session = Depends(get_db)):
    """
    Realiza um depósito em uma conta.
    
    - **conta_id**: ID da conta
    - **valor**: Valor a depositar (deve ser positivo)
    """
    # Busca saldo anterior
    conta_anterior = contas_controller.buscar_conta(db, conta_id)
    if conta_anterior is None:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    saldo_anterior = conta_anterior.saldo
    
    try:
        # Realiza o depósito
        db_conta = contas_controller.depositar(db, conta_id, deposito.valor)
        
        return OperacaoResponse(
            mensagem=f"Depósito de R$ {deposito.valor:.2f} realizado com sucesso!",
            saldo_anterior=saldo_anterior,
            saldo_atual=db_conta.saldo,
            valor_operacao=deposito.valor
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao realizar depósito: {str(e)}")


@app.post("/contas/{conta_id}/sacar", response_model=OperacaoResponse,
          tags=["Operações"], summary="Realizar saque")
def sacar(conta_id: int, saque: SaqueRequest, db: Session = Depends(get_db)):
    """
    Realiza um saque em uma conta.
    Valida se há saldo suficiente antes de efetuar o saque.
    
    - **conta_id**: ID da conta
    - **valor**: Valor a sacar (deve ser positivo)
    """
    # Busca saldo anterior
    conta_anterior = contas_controller.buscar_conta(db, conta_id)
    if conta_anterior is None:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    saldo_anterior = conta_anterior.saldo
    
    try:
        # Realiza o saque
        db_conta = contas_controller.sacar(db, conta_id, saque.valor)
        
        return OperacaoResponse(
            mensagem=f"Saque de R$ {saque.valor:.2f} realizado com sucesso!",
            saldo_anterior=saldo_anterior,
            saldo_atual=db_conta.saldo,
            valor_operacao=saque.valor
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao realizar saque: {str(e)}")


@app.delete("/contas/{conta_id}", status_code=status.HTTP_204_NO_CONTENT,
            tags=["Contas"], summary="Deletar conta")
def deletar_conta(conta_id: int, db: Session = Depends(get_db)):
    """
    Deleta uma conta do sistema.
    
    - **conta_id**: ID da conta a ser deletada
    """
    sucesso = contas_controller.deletar_conta(db, conta_id)
    
    if not sucesso:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    return None


# ==================== ENDPOINTS DE TRANSAÇÕES ====================

@app.get("/contas/{conta_id}/transacoes", response_model=List[TransacaoResponse],
         tags=["Transações"], summary="Listar transações")
def listar_transacoes(conta_id: int, db: Session = Depends(get_db)):
    """
    Lista todas as transações de uma conta.
    Demonstra estrutura de repetição percorrendo a lista de transações.
    
    - **conta_id**: ID da conta
    """
    try:
        transacoes = transacoes_controller.listar_transacoes(db, conta_id)
        return transacoes
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/contas/{conta_id}/estatisticas", tags=["Transações"],
         summary="Obter estatísticas da conta")
def obter_estatisticas(conta_id: int, db: Session = Depends(get_db)):
    """
    Retorna estatísticas sobre as transações de uma conta.
    
    - **conta_id**: ID da conta
    """
    # Verifica se a conta existe
    conta = contas_controller.buscar_conta(db, conta_id)
    if conta is None:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    try:
        estatisticas = transacoes_controller.obter_estatisticas_conta(db, conta_id)
        return estatisticas
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter estatísticas: {str(e)}")


# ==================== ENDPOINT RAIZ ====================

@app.get("/", tags=["Info"], summary="Informações da API")
def root():
    """
    Endpoint raiz com informações sobre a API.
    """
    return {
        "mensagem": "API de Controle Bancário",
        "versao": "1.0.0",
        "descricao": "API para simulação de operações bancárias com POO",
        "documentacao": "/docs",
        "integrantes": [
            "Pedro",
            "Athus",
            "Autran"
        ]
    }


@app.get("/health", tags=["Info"], summary="Health check")
def health_check():
    """
    Verifica se a API está funcionando.
    """
    return {"status": "ok", "message": "API funcionando corretamente"}
