"""OrderManager - modulo com alta complexidade para Aula 4.

Este codigo tem propositalmente:
- Alta complexidade ciclomatica (radon cc deve mostrar B/C)
- Metodos longos
- Sem testes
- Logica embaralhada

O aluno deve:
1. Gerar testes para atingir 70% coverage
2. Analisar mutmut-results.txt (pre-gerado)
3. Refatorar reduzindo complexidade (com radon cc antes/depois)
"""

from decimal import Decimal
from typing import Any


class OrderManager:
    """Gerencia pedidos e calcula totais."""

    def __init__(self) -> None:
        self.orders: list[dict[str, Any]] = []
        self.discount_rules: dict[str, Decimal] = {
            "VIP": Decimal("0.20"),
            "GOLD": Decimal("0.15"),
            "SILVER": Decimal("0.10"),
        }

    def add_order(self, items: list[dict], customer_type: str, region: str) -> dict[str, Any]:
        """Adiciona um pedido e calcula o total com descontos e taxas."""
        if not items:
            return {"error": "empty order"}
        total = Decimal("0")
        for item in items:
            price = item.get("price", 0)
            qty = item.get("quantity", 0)
            if price <= 0 or qty <= 0:
                continue
            subtotal = Decimal(str(price)) * Decimal(str(qty))
            if item.get("category") == "ELETRONICOS":
                if qty >= 5:
                    subtotal = subtotal * Decimal("0.95")
                elif qty >= 3:
                    subtotal = subtotal * Decimal("0.98")
            elif item.get("category") == "LIVROS":
                if qty >= 10:
                    subtotal = subtotal * Decimal("0.90")
            total += subtotal
        discount = Decimal("0")
        if customer_type in self.discount_rules:
            discount = self.discount_rules[customer_type]
        else:
            if region == "NORTE":
                discount = Decimal("0.05")
            elif region == "SUL":
                discount = Decimal("0.03")
        total_after_discount = total * (Decimal("1") - discount)
        tax = Decimal("0")
        if region == "SUDESTE":
            tax = total_after_discount * Decimal("0.18")
        elif region == "NORDESTE":
            tax = total_after_discount * Decimal("0.12")
        elif region == "CENTRO_OESTE":
            tax = total_after_discount * Decimal("0.15")
        else:
            tax = total_after_discount * Decimal("0.10")
        final_total = total_after_discount + tax
        order_id = len(self.orders) + 1
        order = {
            "id": order_id,
            "items": items,
            "customer_type": customer_type,
            "region": region,
            "subtotal": total,
            "discount": discount,
            "tax": tax,
            "total": final_total,
        }
        self.orders.append(order)
        return order

    def get_order_summary(self, order_id: int) -> dict[str, Any]:
        """Retorna resumo do pedido por ID."""
        for order in self.orders:
            if order["id"] == order_id:
                summary = {
                    "id": order["id"],
                    "total": order["total"],
                    "item_count": len(order["items"]),
                }
                if order["discount"] > 0:
                    summary["savings"] = order["subtotal"] * order["discount"]
                return summary
        return {"error": "order not found"}

    def list_orders_by_region(self, region: str) -> list[dict[str, Any]]:
        """Lista pedidos de uma regiao."""
        result = []
        for order in self.orders:
            if order["region"] == region:
                result.append(order)
        if not result:
            return []
        return sorted(result, key=lambda x: x["total"], reverse=True)

    def cancel_order(self, order_id: int) -> dict[str, Any]:
        """Cancela um pedido."""
        for i, order in enumerate(self.orders):
            if order["id"] == order_id:
                if order["total"] > Decimal("10000"):
                    return {"error": "high value order requires manual cancellation"}
                self.orders.pop(i)
                return {"status": "cancelled", "id": order_id}
        return {"error": "order not found"}
