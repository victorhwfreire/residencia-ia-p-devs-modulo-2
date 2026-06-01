"""Snippet 2 - Bug de logica e falha silenciosa.

O aluno deve identificar:
1. try/except generico que esconde erros
2. Logica que pode causar divisao por zero
3. Nome de funcao confuso
"""


def calc(x, y):
    try:
        r = x / y
        if r > 0:
            return r
        return 0
    except:
        return None


def get_data(user_id):
    try:
        # Simulacao de busca no banco
        data = {"id": user_id, "name": "User " + str(user_id)}
        return data
    except Exception:
        pass
