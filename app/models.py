from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class ContaModel(Base):
    """
    Modelo de banco de dados para Contas.
    Representa a tabela 'contas' no SQLite.
    """
    __tablename__ = "contas"
    
    id = Column(Integer, primary_key=True, index=True)
    titular = Column(String, nullable=False)
    tipo = Column(String, nullable=False)  # 'corrente' ou 'poupanca'
    saldo = Column(Float, default=0.0)
    data_criacao = Column(DateTime, default=datetime.now)
    
    # Relacionamento com transações
    transacoes = relationship("TransacaoModel", back_populates="conta", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Conta(id={self.id}, titular='{self.titular}', tipo='{self.tipo}', saldo={self.saldo})>"


class TransacaoModel(Base):
    """
    Modelo de banco de dados para Transações.
    Representa a tabela 'transacoes' no SQLite.
    """
    __tablename__ = "transacoes"
    
    id = Column(Integer, primary_key=True, index=True)
    conta_id = Column(Integer, ForeignKey("contas.id"), nullable=False)
    tipo = Column(String, nullable=False)  # 'depósito' ou 'saque'
    valor = Column(Float, nullable=False)
    data = Column(DateTime, default=datetime.now)
    saldo_apos = Column(Float, nullable=False)
    
    # Relacionamento com conta
    conta = relationship("ContaModel", back_populates="transacoes")
    
    def __repr__(self):
        return f"<Transacao(id={self.id}, tipo='{self.tipo}', valor={self.valor}, data={self.data})>"
