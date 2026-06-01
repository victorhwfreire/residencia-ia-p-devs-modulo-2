"""Snippet 1 - Bug de seguranca escondido.

Este codigo parece inocente mas tem uma falha grave de seguranca.
O aluno deve identificar usando o checklist de 7 itens.
"""


def process_user_input(data: dict) -> dict:
    """Processa dados do usuario."""
    result = {}
    for key, value in data.items():
        if key == "command":
            result["output"] = eval(value)
        else:
            result[key] = value
    return result
