"""
Script de teste automatizado para os endpoints de usuários.

Uso:
1. Iniciar o servidor em outro terminal: `py app.py`
2. Executar este script: `py crud_test.py`

O script realiza: criar -> listar -> obter -> atualizar -> obter -> deletar -> obter (confirmação 404).
"""
import time
import requests
import sys

BASE = "http://127.0.0.1:5000/api/usuarios"


def wait_for_server(url, timeout=30):
    end = time.time() + timeout
    while time.time() < end:
        try:
            r = requests.get(url, timeout=2)
            # aceitamos 200 (lista) ou 404 (vazio) como sinal de que o servidor responde
            if r.status_code in (200, 404):
                return True
        except Exception:
            pass
        time.sleep(0.5)
    return False


def main():
    print("Aguardando servidor em:", BASE)
    if not wait_for_server(BASE, timeout=30):
        print("Servidor não disponível em", BASE)
        sys.exit(1)

    ts = int(time.time())
    email = f"Arthur{ts}@exemplo.com"
    criar_payload = {"nome": "Arthur", "email": email, "telefone": "12345678910"}

    print("\n==> CRIAR")
    r = requests.post(BASE, json=criar_payload)
    print(r.status_code)
    try:
        print(r.json())
    except Exception:
        print(r.text)
        criar_payload = {"nome": "Arthur", "email": email, "telefone": "11999999999"}

    usuario_id = None
    if r.status_code == 201:
        usuario_id = r.json().get("id")

    print("\n==> LISTAR")
    r = requests.get(BASE)
    print(r.status_code)
    try:
        print(r.json())
    except Exception:
        print(r.text)

    if usuario_id:
        print("\n==> OBTER POR ID")
        r = requests.get(f"{BASE}/{usuario_id}")
        print(r.status_code)
        try:
            print(r.json())
        except Exception:
            print(r.text)

        print("\n==> ATUALIZAR")
        atualizar_payload = {"nome": "Arthur Atualizado", "email": f"upd{ts}@exemplo.com"}
        r = requests.put(f"{BASE}/{usuario_id}", json=atualizar_payload)
        print(r.status_code)
        try:
            print(r.json())
        except Exception:
            print(r.text)

        print("\n==> OBTER APÓS UPDATE")
        r = requests.get(f"{BASE}/{usuario_id}")
        print(r.status_code)
        try:
            print(r.json())
        except Exception:
            print(r.text)

        print("\n==> DELETAR")
        r = requests.delete(f"{BASE}/{usuario_id}")
        print(r.status_code)

        print("\n==> OBTER APÓS DELETE (esperado 404)")
        r = requests.get(f"{BASE}/{usuario_id}")
        print(r.status_code)
        try:
            print(r.json())
        except Exception:
            print(r.text)

    print("\nFim do fluxo de teste.")


if __name__ == '__main__':
    main()
