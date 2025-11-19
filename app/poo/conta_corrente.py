from app.poo.conta import Conta


class ContaCorrente(Conta):
    """
    Classe que representa uma Conta Corrente.
    Demonstra HERANÇA (herda de Conta) e POLIMORFISMO (sobrescreve calcular_rendimento).
    """
    
    TAXA_MANUTENCAO = 10.0  # Taxa mensal de manutenção
    
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        super().__init__(titular, saldo_inicial)
        self.__limite_especial = 500.0  # Limite para cheque especial
    
    @property
    def limite_especial(self) -> float:
        return self.__limite_especial
    
    def sacar(self, valor: float) -> bool:
        """
        Sobrescreve o método sacar para permitir uso do limite especial.
        Estrutura de decisão mais complexa.
        """
        if valor <= 0:
            raise ValueError("Valor de saque deve ser positivo")
        
        # Permite saque até o limite especial
        saldo_disponivel = self.saldo + self.__limite_especial
        
        if valor > saldo_disponivel:
            raise ValueError(f"Saldo insuficiente. Disponível: R$ {saldo_disponivel:.2f}")
        
        # Usa o método da classe pai para realizar o saque
        return super().sacar(valor)
    
    def calcular_rendimento(self) -> float:
        """
        Implementação do método abstrato (POLIMORFISMO).
        Conta corrente não tem rendimento, apenas cobra taxa de manutenção.
        """
        return -self.TAXA_MANUTENCAO
    
    def cobrar_taxa_manutencao(self) -> bool:
        """Cobra a taxa de manutenção mensal"""
        if self.saldo >= self.TAXA_MANUTENCAO:
            # Acessa diretamente o método privado da classe pai
            return super().sacar(self.TAXA_MANUTENCAO)
        return False
