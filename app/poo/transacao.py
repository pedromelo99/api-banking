from abc import ABC, abstractmethod
from datetime import datetime


class Transacao(ABC):
    """
    Classe abstrata que representa uma transação bancária.
    Demonstra o conceito de ABSTRAÇÃO em POO.
    """
    
    def __init__(self, valor: float):
        self.valor = valor
        self.data = datetime.now()
    
    @abstractmethod
    def executar(self, conta):
        """Método abstrato que deve ser implementado pelas subclasses"""
        pass
    
    @abstractmethod
    def get_tipo(self) -> str:
        """Retorna o tipo da transação"""
        pass
