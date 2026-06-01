"""Snippet 4 - Teste falso e SQL injection.

O aluno deve identificar:
1. Teste que nunca falha (assert True)
2. SQL formatada com f-string
3. Mock que esconde comportamento real
"""

import sqlite3


def buscar_usuario(nome: str) -> dict | None:
    """Busca usuario por nome."""
    conn = sqlite3.connect("app.db")
    query = f"SELECT * FROM users WHERE name = '{nome}'"
    cursor = conn.execute(query)
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "name": row[1]}
    return None


# Teste que acompanha o codigo
def test_buscar():
    # Mock que nao testa nada
    assert True
