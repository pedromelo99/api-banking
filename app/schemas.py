from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import List, Optional


class ContaBase(BaseModel):
    """Schema base para Conta"""
    titular: str = Field(..., min_length=3, description="Nome do titular da conta")
    tipo: str = Field(..., description="Tipo da conta: 'corrente' ou 'poupanca'")
    
    @field_validator('tipo')
    @classmethod
    def validar_tipo(cls, v):
        if v not in ['corrente', 'poupanca']:
            raise ValueError("Tipo de conta deve ser 'corrente' ou 'poupanca'")
        return v


class ContaCreate(ContaBase):
    """Schema para criação de Conta"""
    saldo_inicial: Optional[float] = Field(default=0.0, ge=0, description="Saldo inicial da conta")


class ContaResponse(ContaBase):
    """Schema para resposta de Conta"""
    id: int
    saldo: float
    data_criacao: datetime
    
    class Config:
        from_attributes = True


class TransacaoBase(BaseModel):
    """Schema base para Transação"""
    valor: float = Field(..., gt=0, description="Valor da transação (deve ser positivo)")


class DepositoRequest(TransacaoBase):
    """Schema para requisição de depósito"""
    pass


class SaqueRequest(TransacaoBase):
    """Schema para requisição de saque"""
    pass


class TransacaoResponse(BaseModel):
    """Schema para resposta de Transação"""
    id: int
    tipo: str
    valor: float
    data: datetime
    saldo_apos: float
    
    class Config:
        from_attributes = True


class ContaComTransacoes(ContaResponse):
    """Schema para Conta com suas transações"""
    transacoes: List[TransacaoResponse] = []
    
    class Config:
        from_attributes = True


class SaldoResponse(BaseModel):
    """Schema para resposta de consulta de saldo"""
    conta_id: int
    titular: str
    tipo: str
    saldo: float
    rendimento_proximo_mes: float


class OperacaoResponse(BaseModel):
    """Schema para resposta de operações (depósito/saque)"""
    mensagem: str
    saldo_anterior: float
    saldo_atual: float
    valor_operacao: float
