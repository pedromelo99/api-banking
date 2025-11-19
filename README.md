# API de Controle de Contas Bancárias

### Projeto POO + FastAPI | Tema 5 -- Educação Financeira

## Integrantes do Grupo

- Nome: Pedro - Matrícula: [Preencher]
- Nome: Athus - Matrícula: [Preencher]
- Nome: Autran - Matrícula: [Preencher]

## Sobre o Projeto

Esta API simula operações bancárias básicas, aplicando os principais conceitos de Programação Orientada a Objetos (POO) com Python e FastAPI.

O objetivo é permitir:

- Abrir contas bancárias
- Consultar saldo
- Realizar depósitos
- Realizar saques
- Listar transações
- Calcular rendimento de contas

Foram implementadas duas modalidades de conta:

- Conta Corrente
- Conta Poupança

## Requisitos Atendidos

### Programação Orientada a Objetos

- **Classe base**: `Conta` (abstrata)
- **Herança**: `ContaCorrente` e `ContaPoupanca` herdam de `Conta`
- **Polimorfismo**: método `calcular_rendimento()` sobrescrito nas subclasses
- **Abstração**: classe abstrata `Transacao`
- **Encapsulamento**: atributos privados e métodos específicos para saque, depósito e validação

### Estruturas de Decisão

- Validação de saldo antes de permitir saques
- Validação de valores positivos para depósitos e saques
- Verificação de tipo de conta

### Estruturas de Repetição

- Listagem de todas as transações da conta
- Cálculo de estatísticas percorrendo lista de transações

### Estrutura de Dados

- Uso de **listas** para armazenar transações
- Uso de **dicionários** para retornar estatísticas

### API com CRUD

- Endpoints organizados para criação, consulta e operações bancárias
- Operações completas: Create, Read, Update (via operações), Delete

### Banco de Dados

- **SQLite** com SQLAlchemy ORM
- Persistência de contas e transações

## Estrutura de Pastas

```
api-banking/
│── app/
│   ├── __init__.py
│   ├── main.py              # API FastAPI com todos os endpoints
│   ├── database.py          # Configuração SQLite
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Schemas Pydantic
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── contas_controller.py      # Lógica de negócio para contas
│   │   └── transacoes_controller.py  # Lógica de negócio para transações
│   └── poo/
│       ├── __init__.py
│       ├── conta.py              # Classe base abstrata
│       ├── conta_corrente.py     # Herança - Conta Corrente
│       ├── conta_poupanca.py     # Herança - Conta Poupança
│       ├── transacao.py          # Classe abstrata Transacao
│       └── deposito_saque.py     # Classes concretas Deposito e Saque
├── requirements.txt
├── .gitignore
└── README.md
```

## Como Rodar o Projeto

### 1. Clonar o repositório:

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### 2. Criar ambiente virtual:

```bash
python -m venv venv
```

Ativar:

**Windows (PowerShell)**
```bash
.\venv\Scripts\Activate.ps1
```

**Windows (CMD)**
```bash
venv\Scripts\activate
```

**Linux/Mac**
```bash
source venv/bin/activate
```

### 3. Instalar dependências:

```powershell
.\venv\Scripts\pip.exe install -r requirements.txt
```

**Ou se o ambiente virtual estiver ativado:**
```powershell
pip install -r requirements.txt
```

### 4. Rodar o servidor FastAPI:

**Opção 1 (Recomendada) - Usando o Python do ambiente virtual:**
```powershell
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

**Opção 2 - Ativando o ambiente virtual primeiro:**
```powershell
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
```

**Nota:** Se tiver erro de permissão no PowerShell, execute primeiro:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 5. Acessar a documentação interativa:

Abra seu navegador e acesse:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **API Info:** http://localhost:8000/

## Endpoints Principais

| Método | Rota                          | Descrição                  |
|--------|-------------------------------|----------------------------|
| GET    | /                             | Informações da API         |
| GET    | /health                       | Health check               |
| POST   | /contas/                      | Criar conta                |
| GET    | /contas/                      | Listar todas as contas     |
| GET    | /contas/{id}                  | Consultar saldo            |
| POST   | /contas/{id}/depositar        | Depositar dinheiro         |
| POST   | /contas/{id}/sacar            | Sacar dinheiro             |
| DELETE | /contas/{id}                  | Deletar conta              |
| GET    | /contas/{id}/transacoes       | Listar transações          |
| GET    | /contas/{id}/estatisticas     | Estatísticas da conta      |

## Conceitos de POO Aplicados

### 1. Classe Base Abstrata (Conta)

**Arquivo**: `app/poo/conta.py`

Contém:
- Atributos privados: `__titular`, `__saldo`, `__transacoes` (encapsulamento)
- Métodos: `depositar()`, `sacar()`, `listar_transacoes()`
- Método abstrato: `calcular_rendimento()` (deve ser implementado pelas subclasses)

### 2. Herança

**Arquivos**: `app/poo/conta_corrente.py` e `app/poo/conta_poupanca.py`

- **ContaCorrente** herda de **Conta**
  - Possui limite especial
  - Taxa de manutenção
  - Rendimento negativo (cobra taxa)

- **ContaPoupanca** herda de **Conta**
  - Rendimento de 0.5% ao mês
  - Método para aplicar rendimento

### 3. Polimorfismo

O método `calcular_rendimento()` é implementado de forma diferente em cada subclasse:

```python
# ContaCorrente
def calcular_rendimento(self) -> float:
    return -self.TAXA_MANUTENCAO  # Retorna valor negativo (taxa)

# ContaPoupanca
def calcular_rendimento(self) -> float:
    return self.saldo * self.TAXA_RENDIMENTO  # Retorna valor positivo (rendimento)
```

### 4. Abstração

**Arquivo**: `app/poo/transacao.py`

A classe `Transacao` é abstrata e define o contrato que as subclasses devem seguir:
- `executar(conta)` - método abstrato
- `get_tipo()` - método abstrato

**Arquivo**: `app/poo/deposito_saque.py`

Classes concretas `Deposito` e `Saque` implementam os métodos abstratos.

### 5. Encapsulamento

Atributos privados (com `__`) são acessados apenas através de propriedades:

```python
@property
def saldo(self) -> float:
    return self.__saldo
```

## Exemplo de Uso

### Criar conta poupança:
```bash
POST /contas/
{
  "titular": "Maria Silva",
  "tipo": "poupanca",
  "saldo_inicial": 1000.0
}
```

**Resposta:**
```json
{
  "titular": "Maria Silva",
  "tipo": "poupanca",
  "id": 1,
  "saldo": 1000.0,
  "data_criacao": "2025-11-18T10:30:00"
}
```

### Depósito:
```bash
POST /contas/1/depositar
{
  "valor": 200.0
}
```

**Resposta:**
```json
{
  "mensagem": "Depósito de R$ 200.00 realizado com sucesso!",
  "saldo_anterior": 1000.0,
  "saldo_atual": 1200.0,
  "valor_operacao": 200.0
}
```

### Saque:
```bash
POST /contas/1/sacar
{
  "valor": 100.0
}
```

**Resposta:**
```json
{
  "mensagem": "Saque de R$ 100.00 realizado com sucesso!",
  "saldo_anterior": 1200.0,
  "saldo_atual": 1100.0,
  "valor_operacao": 100.0
}
```

### Consultar saldo e rendimento:
```bash
GET /contas/1
```

**Resposta:**
```json
{
  "conta_id": 1,
  "titular": "Maria Silva",
  "tipo": "poupanca",
  "saldo": 1100.0,
  "rendimento_proximo_mes": 5.5
}
```

### Listar transações:
```bash
GET /contas/1/transacoes
```

**Resposta:**
```json
[
  {
    "id": 2,
    "tipo": "saque",
    "valor": 100.0,
    "data": "2025-11-18T10:35:00",
    "saldo_apos": 1100.0
  },
  {
    "id": 1,
    "tipo": "depósito",
    "valor": 200.0,
    "data": "2025-11-18T10:32:00",
    "saldo_apos": 1200.0
  }
]
```

### Obter estatísticas:
```bash
GET /contas/1/estatisticas
```

**Resposta:**
```json
{
  "total_depositado": 200.0,
  "total_sacado": 100.0,
  "numero_depositos": 1,
  "numero_saques": 1,
  "numero_total_transacoes": 2
}
```

## Tecnologias Utilizadas

- **Python 3.10+** (testado com Python 3.14)
- **FastAPI 0.121+** - Framework web moderno e rápido
- **Uvicorn 0.38+** - Servidor ASGI de alta performance
- **SQLAlchemy 2.0+** - ORM para banco de dados
- **Pydantic 2.12+** - Validação de dados e serialização
- **SQLite** - Banco de dados embutido (sem instalação necessária)
- **Requests 2.32+** - Biblioteca HTTP para testes

## Recursos Adicionais

- ✅ Documentação interativa automática (Swagger UI e ReDoc)
- ✅ Validação automática de dados com Pydantic
- ✅ Tratamento de erros com mensagens descritivas
- ✅ Banco de dados persistente com SQLite (arquivo `banco_dados.db`)
- ✅ Hot reload durante desenvolvimento
- ✅ API RESTful seguindo boas práticas
- ✅ Código totalmente comentado e documentado
- ✅ Script de testes automatizados incluído

## 📝 Observações Importantes

- O arquivo `banco_dados.db` será criado automaticamente na primeira execução
- As dependências são instaladas no ambiente virtual (pasta `venv/`)
- A API roda por padrão na porta 8000
- Use `Ctrl+C` no terminal para parar o servidor

## 🎓 Objetivos Pedagógicos Alcançados

Este projeto demonstra de forma prática:

✅ **Abstração** - Classes abstratas que definem contratos
✅ **Encapsulamento** - Dados protegidos com acesso controlado
✅ **Herança** - Reutilização de código entre classes
✅ **Polimorfismo** - Mesmo método, comportamentos diferentes
✅ **Estruturas de Controle** - If/else, loops, validações
✅ **Estruturas de Dados** - Listas, dicionários, persistência
✅ **API REST** - CRUD completo e funcional
✅ **Banco de Dados** - Relacionamentos e transações

## 📚 Documentação Adicional

- **INSTALACAO.md** - Guia rápido de instalação
- **CONCEITOS_POO.md** - Explicação detalhada dos conceitos POO
- **EXEMPLOS_REQUISICOES.md** - Exemplos de todas as requisições
- **CHECKLIST.md** - Lista de requisitos atendidos
- **ESTRUTURA.md** - Visão geral da estrutura do projeto

## 📧 Suporte

Para dúvidas ou problemas:
1. Verifique a documentação em `INSTALACAO.md`
2. Consulte os exemplos em `EXEMPLOS_REQUISICOES.md`
3. Execute o script de testes: `python test_api.py`

## Licença

Projeto acadêmico - Programação Orientada a Objetos

---

**Desenvolvido por:** Pedro, Athus e Autran  
**Tema:** Educação Financeira - Sistema Bancário  
**Data:** Novembro 2025
