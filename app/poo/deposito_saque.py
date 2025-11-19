from app.poo.transacao import Transacao


class Deposito(Transacao):
    """
    Classe concreta que representa um depósito.
    Herda de Transacao (classe abstrata).
    """
    
    def executar(self, conta):
        """Executa a operação de depósito"""
        conta.depositar(self.valor)
    
    def get_tipo(self) -> str:
        return "depósito"


class Saque(Transacao):
    """
    Classe concreta que representa um saque.
    Herda de Transacao (classe abstrata).
    """
    
    def executar(self, conta):
        """Executa a operação de saque"""
        conta.sacar(self.valor)
    
    def get_tipo(self) -> str:
        return "saque"
