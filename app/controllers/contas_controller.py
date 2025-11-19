from sqlalchemy.orm import Session
from app.models import ContaModel, TransacaoModel
from app.poo.conta_corrente import ContaCorrente
from app.poo.conta_poupanca import ContaPoupanca
from typing import Optional


def criar_conta_poo(titular: str, tipo: str, saldo_inicial: float = 0.0):
    """
    Cria uma instância de conta POO baseada no tipo.
    Retorna ContaCorrente ou ContaPoupanca.
    """
    if tipo == "corrente":
        return ContaCorrente(titular, saldo_inicial)
    elif tipo == "poupanca":
        return ContaPoupanca(titular, saldo_inicial)
    else:
        raise ValueError("Tipo de conta inválido")


def criar_conta(db: Session, titular: str, tipo: str, saldo_inicial: float = 0.0) -> ContaModel:
    """
    Cria uma nova conta no banco de dados.
    """
    # Cria a conta no banco
    db_conta = ContaModel(
        titular=titular,
        tipo=tipo,
        saldo=saldo_inicial
    )
    db.add(db_conta)
    db.commit()
    db.refresh(db_conta)
    
    return db_conta


def buscar_conta(db: Session, conta_id: int) -> Optional[ContaModel]:
    """
    Busca uma conta pelo ID.
    """
    return db.query(ContaModel).filter(ContaModel.id == conta_id).first()


def listar_contas(db: Session, skip: int = 0, limit: int = 100):
    """
    Lista todas as contas com paginação.
    """
    return db.query(ContaModel).offset(skip).limit(limit).all()


def depositar(db: Session, conta_id: int, valor: float) -> ContaModel:
    """
    Realiza um depósito em uma conta.
    Utiliza a lógica POO e persiste no banco.
    """
    # Busca a conta no banco
    db_conta = buscar_conta(db, conta_id)
    if not db_conta:
        raise ValueError("Conta não encontrada")
    
    # Cria objeto POO com saldo atual
    conta_poo = criar_conta_poo(db_conta.titular, db_conta.tipo, db_conta.saldo)
    
    # Executa o depósito usando lógica POO
    conta_poo.depositar(valor)
    
    # Atualiza o saldo no banco
    db_conta.saldo = conta_poo.saldo
    
    # Registra a transação no banco
    transacao = TransacaoModel(
        conta_id=conta_id,
        tipo="depósito",
        valor=valor,
        saldo_apos=conta_poo.saldo
    )
    db.add(transacao)
    db.commit()
    db.refresh(db_conta)
    
    return db_conta


def sacar(db: Session, conta_id: int, valor: float) -> ContaModel:
    """
    Realiza um saque em uma conta.
    Utiliza a lógica POO e persiste no banco.
    """
    # Busca a conta no banco
    db_conta = buscar_conta(db, conta_id)
    if not db_conta:
        raise ValueError("Conta não encontrada")
    
    # Cria objeto POO com saldo atual
    conta_poo = criar_conta_poo(db_conta.titular, db_conta.tipo, db_conta.saldo)
    
    # Executa o saque usando lógica POO (pode lançar exceção)
    conta_poo.sacar(valor)
    
    # Atualiza o saldo no banco
    db_conta.saldo = conta_poo.saldo
    
    # Registra a transação no banco
    transacao = TransacaoModel(
        conta_id=conta_id,
        tipo="saque",
        valor=valor,
        saldo_apos=conta_poo.saldo
    )
    db.add(transacao)
    db.commit()
    db.refresh(db_conta)
    
    return db_conta


def calcular_rendimento(db: Session, conta_id: int) -> float:
    """
    Calcula o rendimento futuro de uma conta.
    Demonstra polimorfismo: cada tipo de conta calcula diferente.
    """
    db_conta = buscar_conta(db, conta_id)
    if not db_conta:
        raise ValueError("Conta não encontrada")
    
    # Cria objeto POO
    conta_poo = criar_conta_poo(db_conta.titular, db_conta.tipo, db_conta.saldo)
    
    # Chama método polimórfico
    return conta_poo.calcular_rendimento()


def deletar_conta(db: Session, conta_id: int) -> bool:
    """
    Deleta uma conta do banco de dados.
    """
    db_conta = buscar_conta(db, conta_id)
    if not db_conta:
        return False
    
    db.delete(db_conta)
    db.commit()
    return True
