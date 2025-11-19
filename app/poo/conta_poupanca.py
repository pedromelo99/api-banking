from app.poo.conta import Conta


class ContaPoupanca(Conta):
    """
    Classe que representa uma Conta Poupança.
    Demonstra HERANÇA (herda de Conta) e POLIMORFISMO (sobrescreve calcular_rendimento).
    """
    
    TAXA_RENDIMENTO = 0.005  # 0.5% ao mês
    
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        super().__init__(titular, saldo_inicial)
        self.__aniversario_conta = 1  # Dia do mês que rende
    
    @property
    def aniversario_conta(self) -> int:
        return self.__aniversario_conta
    
    def calcular_rendimento(self) -> float:
        """
        Implementação do método abstrato (POLIMORFISMO).
        Conta poupança calcula rendimento com base na taxa definida.
        Estrutura de decisão para verificar saldo positivo.
        """
        if self.saldo > 0:
            rendimento = self.saldo * self.TAXA_RENDIMENTO
            return rendimento
        return 0.0
    
    def aplicar_rendimento(self) -> float:
        """
        Aplica o rendimento ao saldo da conta.
        Retorna o valor do rendimento aplicado.
        """
        rendimento = self.calcular_rendimento()
        
        if rendimento > 0:
            self.depositar(rendimento)
            return rendimento
        return 0.0
    
    def get_taxa_rendimento_percentual(self) -> float:
        """Retorna a taxa de rendimento em percentual"""
        return self.TAXA_RENDIMENTO * 100
