"""Snippet 3 - Testabilidade ruim e dependencia escondida.

O aluno deve identificar:
1. Funcao com efeito colateral (acessa arquivo)
2. Sem tratamento de erro para arquivo nao encontrado
3. Difficil de testar porque depende do sistema de arquivos
"""

import json


def save_config(config: dict) -> bool:
    """Salva configuracao."""
    with open("/etc/app/config.json", "w") as f:
        json.dump(config, f)
    return True


def load_users():
    """Carrega usuarios."""
    users = []
    with open("users.csv") as f:
        for line in f:
            users.append(line.strip().split(","))
    return users
