from sqlalchemy.orm import Session
from app.models import TransacaoModel, ContaModel
from typing import List


def listar_transacoes(db: Session, conta_id: int) -> List[TransacaoModel]:
    """
    Lista todas as transações de uma conta específica.
    Demonstra uso de estrutura de repetição e estrutura de dados (lista).
    """
    # Verifica se a conta existe
    conta = db.query(ContaModel).filter(ContaModel.id == conta_id).first()
    if not conta:
        raise ValueError("Conta não encontrada")
    
    # Busca todas as transações da conta
    transacoes = db.query(TransacaoModel).filter(
        TransacaoModel.conta_id == conta_id
    ).order_by(TransacaoModel.data.desc()).all()
    
    return transacoes


def buscar_transacao(db: Session, transacao_id: int) -> TransacaoModel:
    """
    Busca uma transação específica pelo ID.
    """
    transacao = db.query(TransacaoModel).filter(
        TransacaoModel.id == transacao_id
    ).first()
    
    if not transacao:
        raise ValueError("Transação não encontrada")
    
    return transacao


def contar_transacoes(db: Session, conta_id: int, tipo: str = None) -> int:
    """
    Conta o número de transações de uma conta.
    Pode filtrar por tipo (depósito ou saque).
    """
    query = db.query(TransacaoModel).filter(TransacaoModel.conta_id == conta_id)
    
    # Estrutura de decisão para filtrar por tipo
    if tipo:
        query = query.filter(TransacaoModel.tipo == tipo)
    
    return query.count()


def obter_estatisticas_conta(db: Session, conta_id: int) -> dict:
    """
    Retorna estatísticas sobre as transações de uma conta.
    Demonstra uso de estruturas de repetição e decisão.
    """
    transacoes = listar_transacoes(db, conta_id)
    
    # Inicializa contadores
    total_depositado = 0.0
    total_sacado = 0.0
    num_depositos = 0
    num_saques = 0
    
    # Estrutura de repetição para calcular estatísticas
    for transacao in transacoes:
        if transacao.tipo == "depósito":
            total_depositado += transacao.valor
            num_depositos += 1
        elif transacao.tipo == "saque":
            total_sacado += transacao.valor
            num_saques += 1
    
    return {
        "total_depositado": total_depositado,
        "total_sacado": total_sacado,
        "numero_depositos": num_depositos,
        "numero_saques": num_saques,
        "numero_total_transacoes": len(transacoes)
    }
