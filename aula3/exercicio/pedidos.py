"""Modulo de pedidos - versao com type hints e docstrings basicas.

Evolucao da Aula 1: o aluno aplicou o prompt framework e gerou este codigo
melhorado. Agora, na Aula 3, o objetivo eh gerar testes para ele.

Instrucoes:
- Nao altere este arquivo
- Gere testes em tests/test_pedidos.py
- Execute pytest --cov para medir cobertura
"""

from decimal import Decimal
from typing import Any


def calcular_total(preco: Decimal, quantidade: int) -> Decimal:
    """Calcula o valor total de um item.

    Args:
        preco: Preco unitario. Deve ser maior que zero.
        quantidade: Quantidade de itens. Deve ser maior ou igual a 1.

    Returns:
        Valor total. Se o total for maior que 1000, aplica desconto de 10%.

    Raises:
        ValueError: Se preco <= 0 ou quantidade < 1.
    """
    if preco <= 0:
        raise ValueError("preco deve ser maior que zero")
    if quantidade < 1:
        raise ValueError("quantidade deve ser maior ou igual a 1")
    total = preco * quantidade
    if total > Decimal("1000"):
        total = total * Decimal("0.9")
    return total


def processar_pedido(itens: list[dict[str, Any]]) -> dict[str, Any]:
    """Processa uma lista de itens de pedido.

    Args:
        itens: Lista de dicts com chaves 'preco' (Decimal) e 'quantidade' (int).

    Returns:
        Dict com 'total' (Decimal) ou 'erro' (str).
    """
    if not itens:
        return {"erro": "pedido vazio"}
    total = Decimal("0")
    for item in itens:
        try:
            preco = Decimal(str(item.get("preco", 0)))
            qtd = int(item.get("quantidade", 0))
            total += calcular_total(preco, qtd)
        except (ValueError, TypeError) as e:
            return {"erro": f"item invalido: {e}"}
    return {"total": total}


def validar_item(nome: str, categoria: int) -> bool:
    """Valida se um item pode ser adicionado ao pedido.

    Args:
        nome: Nome do item. Nao pode ser vazio.
        categoria: Codigo da categoria. Deve ser >= 0.

    Returns:
        True se valido, False caso contrario.
    """
    return len(nome.strip()) > 0 and categoria >= 0


def somar_adicionais(
    base: Decimal,
    opcional1: Decimal | None = None,
    opcional2: Decimal | None = None,
    opcional3: Decimal | None = None,
) -> Decimal:
    """Soma adicionais ao valor base.

    Args:
        base: Valor inicial.
        opcional1: Valor adicional opcional.
        opcional2: Valor adicional opcional.
        opcional3: Valor adicional opcional.

    Returns:
        Soma de base com todos os opcionais fornecidos.
    """
    total = base
    for opcional in (opcional1, opcional2, opcional3):
        if opcional is not None:
            total += opcional
    return total
