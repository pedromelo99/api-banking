"""
Script de exemplo para testar a API localmente.
Execute após iniciar o servidor FastAPI.

Certifique-se de que a API está rodando em http://localhost:8000
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def print_response(titulo, response):
    """Imprime a resposta de forma formatada"""
    print(f"\n{'='*60}")
    print(f"{titulo}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except:
        print(response.text)


def main():
    print("🏦 Testando API de Controle Bancário")
    
    # 1. Verificar se a API está funcionando
    print_response("1. Health Check", requests.get(f"{BASE_URL}/health"))
    
    # 2. Criar conta corrente
    conta_corrente = {
        "titular": "João Silva",
        "tipo": "corrente",
        "saldo_inicial": 500.0
    }
    response = requests.post(f"{BASE_URL}/contas/", json=conta_corrente)
    print_response("2. Criar Conta Corrente", response)
    conta_corrente_id = response.json()["id"]
    
    # 3. Criar conta poupança
    conta_poupanca = {
        "titular": "Maria Santos",
        "tipo": "poupanca",
        "saldo_inicial": 1000.0
    }
    response = requests.post(f"{BASE_URL}/contas/", json=conta_poupanca)
    print_response("3. Criar Conta Poupança", response)
    conta_poupanca_id = response.json()["id"]
    
    # 4. Listar todas as contas
    print_response("4. Listar Todas as Contas", requests.get(f"{BASE_URL}/contas/"))
    
    # 5. Consultar saldo da conta corrente
    print_response(
        "5. Consultar Saldo (Conta Corrente)",
        requests.get(f"{BASE_URL}/contas/{conta_corrente_id}")
    )
    
    # 6. Realizar depósito
    deposito = {"valor": 250.0}
    print_response(
        "6. Realizar Depósito de R$ 250",
        requests.post(f"{BASE_URL}/contas/{conta_corrente_id}/depositar", json=deposito)
    )
    
    # 7. Realizar saque
    saque = {"valor": 100.0}
    print_response(
        "7. Realizar Saque de R$ 100",
        requests.post(f"{BASE_URL}/contas/{conta_corrente_id}/sacar", json=saque)
    )
    
    # 8. Tentar sacar valor maior que o saldo (deve falhar)
    saque_invalido = {"valor": 10000.0}
    print_response(
        "8. Tentar Saque Inválido (deve falhar)",
        requests.post(f"{BASE_URL}/contas/{conta_corrente_id}/sacar", json=saque_invalido)
    )
    
    # 9. Listar transações da conta corrente
    print_response(
        "9. Listar Transações (Conta Corrente)",
        requests.get(f"{BASE_URL}/contas/{conta_corrente_id}/transacoes")
    )
    
    # 10. Obter estatísticas da conta corrente
    print_response(
        "10. Estatísticas da Conta Corrente",
        requests.get(f"{BASE_URL}/contas/{conta_corrente_id}/estatisticas")
    )
    
    # 11. Consultar saldo da conta poupança (mostrar rendimento)
    print_response(
        "11. Consultar Saldo e Rendimento (Conta Poupança)",
        requests.get(f"{BASE_URL}/contas/{conta_poupanca_id}")
    )
    
    # 12. Operações na conta poupança
    requests.post(f"{BASE_URL}/contas/{conta_poupanca_id}/depositar", json={"valor": 500.0})
    requests.post(f"{BASE_URL}/contas/{conta_poupanca_id}/sacar", json={"valor": 200.0})
    
    print_response(
        "12. Transações da Conta Poupança",
        requests.get(f"{BASE_URL}/contas/{conta_poupanca_id}/transacoes")
    )
    
    print("\n" + "="*60)
    print("✅ Testes concluídos!")
    print("="*60)


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ Erro: Não foi possível conectar à API.")
        print("Certifique-se de que o servidor está rodando em http://localhost:8000")
        print("\nPara iniciar o servidor, execute:")
        print("python -m uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
