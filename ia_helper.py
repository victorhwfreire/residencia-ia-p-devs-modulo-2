#!/usr/bin/env python3
"""Wrapper leve para chamar Ollama local (gemma3:1b) via API REST.

Uso:
    python ia_helper.py "Seu prompt aqui"
    python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file payment.py
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma3:1b"


def ask(prompt: str, model: str = MODEL, timeout: int = 120) -> str:
    """Envia um prompt para o Ollama local e retorna a resposta como string."""
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2,  # mais determinístico para código
            "num_predict": 2048,  # limite de tokens de saída
        },
    }
    try:
        resp = requests.post(OLLAMA_URL, json=payload, timeout=timeout)
        resp.raise_for_status()
        data = resp.json()
        return data.get("response", "").strip()
    except requests.ConnectionError:
        return (
            "[ERRO] Nao foi possivel conectar ao Ollama.\n"
            "Verifique se o servico esta rodando: ollama serve\n"
            "Ou se o modelo foi baixado: ollama pull gemma3:1b"
        )
    except requests.Timeout:
        return "[ERRO] Ollama demorou demais para responder. Tente um prompt mais curto."


def load_prompt_library(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def build_prompt_from_template(template: str, code: str | None = None, context: str | None = None) -> str:
    prompt = template
    if code:
        prompt = prompt.replace("{codigo}", code)
    if context:
        prompt = prompt.replace("{contexto}", context)
    # Remove placeholders nao preenchidos para nao confundir o modelo
    prompt = prompt.replace("{tarefa}", "[tarefa nao especificada]")
    prompt = prompt.replace("{resultados}", "[resultados nao fornecidos]")
    return prompt


def main() -> int:
    parser = argparse.ArgumentParser(description="Chama Ollama local (gemma3:1b)")
    parser.add_argument("prompt", nargs="?", help="Prompt direto (se nao usar --prompt-file)")
    parser.add_argument("--prompt-file", help="Caminho para prompts-offline.json")
    parser.add_argument("--key", help="Chave do prompt na biblioteca (ex: gerar_testes_pytest)")
    parser.add_argument("--code-file", help="Arquivo .py para injetar no placeholder {codigo}")
    parser.add_argument("--context", help="Contexto extra para injetar no placeholder {contexto}")
    parser.add_argument("--model", default=MODEL, help="Modelo Ollama (padrao: gemma3:1b)")
    args = parser.parse_args()

    if args.prompt_file and args.key:
        library = load_prompt_library(args.prompt_file)
        template = library["prompts"][args.key]["template"]
        code = None
        if args.code_file:
            code = Path(args.code_file).read_text(encoding="utf-8")
        prompt = build_prompt_from_template(template, code=code, context=args.context)
    elif args.prompt:
        prompt = args.prompt
    else:
        parser.print_help()
        return 1

    print(f"[ia_helper] Enviando prompt ({len(prompt)} chars) para {args.model}...")
    response = ask(prompt, model=args.model)
    print("\n" + "=" * 60)
    print(response)
    print("=" * 60)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
