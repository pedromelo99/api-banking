from abc import ABC, abstractmethod
from typing import List


class Conta(ABC):
    """
    Classe base abstrata que representa uma conta bancária.
    Demonstra ENCAPSULAMENTO e ABSTRAÇÃO.
    """
    
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        self.__titular = titular  # Atributo privado (encapsulamento)
        self.__saldo = saldo_inicial  # Atributo privado (encapsulamento)
        self.__transacoes: List[dict] = []
    
    @property
    def titular(self) -> str:
        """Getter para titular"""
        return self.__titular
    
    @property
    def saldo(self) -> float:
        """Getter para saldo"""
        return self.__saldo
    
    @property
    def transacoes(self) -> List[dict]:
        """Getter para transações"""
        return self.__transacoes
    
    def depositar(self, valor: float) -> bool:
        """
        Realiza um depósito na conta.
        Estrutura de decisão para validar valor.
        """
        if valor <= 0:
            raise ValueError("Valor de depósito deve ser positivo")
        
        self.__saldo += valor
        self.__registrar_transacao("depósito", valor)
        return True
    
    def sacar(self, valor: float) -> bool:
        """
        Realiza um saque na conta.
        Estrutura de decisão para validar saldo.
        """
        if valor <= 0:
            raise ValueError("Valor de saque deve ser positivo")
        
        # Validação de saldo (estrutura de decisão)
        if self.__saldo < valor:
            raise ValueError("Saldo insuficiente")
        
        self.__saldo -= valor
        self.__registrar_transacao("saque", valor)
        return True
    
    def __registrar_transacao(self, tipo: str, valor: float):
        """Registra uma transação no histórico"""
        from datetime import datetime
        transacao = {
            "tipo": tipo,
            "valor": valor,
            "data": datetime.now().isoformat(),
            "saldo_apos": self.__saldo
        }
        self.__transacoes.append(transacao)
    
    def listar_transacoes(self) -> List[dict]:
        """
        Lista todas as transações da conta.
        Demonstra uso de estrutura de dados (lista).
        """
        # Estrutura de repetição para listar transações
        resultado = []
        for transacao in self.__transacoes:
            resultado.append(transacao)
        return resultado
    
    @abstractmethod
    def calcular_rendimento(self) -> float:
        """
        Método abstrato para cálculo de rendimento.
        Será implementado de forma diferente em cada subclasse (POLIMORFISMO).
        """
        pass
    
    def get_tipo_conta(self) -> str:
        """Retorna o tipo da conta"""
        return self.__class__.__name__
