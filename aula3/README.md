# Aula 3 — Gerar Testes que Realmente Testam

**Data:** Terça, 11/11/2025 · 19h–21h
**Objetivo:** Gerar testes pytest com 4 tipos (caminho feliz, borda, erro, segurança) e identificar "fakes".

---

## Antes da aula

1. Entre na pasta:
   ```powershell
   cd aula3
   ```

2. Instale dependências (se ainda não fez):
   ```powershell
   pip install pytest pytest-cov
   ```

---

## Estrutura da pasta

```
aula3/
├── exercicio/
│   ├── pedidos.py          # Codigo ja melhorado (com type hints)
│   └── tests/
│       └── __init__.py     # Deixe vazio
└── solucao/
    └── tests/
        └── test_pedidos.py # Voce vai criar este arquivo
```

---

## Lab passo a passo

### Passo 1 — Gerar Testes com IA (20 min)

1. Use o prompt pré-calibrado:
   ```powershell
   cd ..
   python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file aula3/exercicio/pedidos.py
   ```

2. Ou escreva manualmente aplicando os 4 tipos:
   - Caminho feliz
   - Borda (lista vazia, zero, None)
   - Erro (exceção esperada)
   - Segurança (se a função recebe dados externos)

3. Cole o resultado em `solucao/tests/test_pedidos.py`.

### Passo 2 — Rodar e Medir Cobertura (15 min)

```powershell
cd aula3
pytest solucao/tests/test_pedidos.py -v
pytest --cov=exercicio solucao/tests/
```

Registre:
- Quantos testes passaram?
- Qual a cobertura de branch?
- Quais linhas não foram cobertas?

### Passo 3 — Caçar Testes Fakes (10 min)

Para cada teste, pergunte:
- Esta asserção pode realmente falhar?
- `assert True` ou `assert is not None` onde a função nunca retorna None?
- O teste de borda realmente testa o limite?

Corrija os fakes encontrados.

---

## Critério de sucesso

- [ ] Suite roda com `pytest` (sem erros)
- [ ] Cobertura > 60%
- [ ] Pelo menos 1 teste de borda e 1 de erro
- [ ] Nenhum teste "fake" identificado

---

## Se der erro

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError` | Verifique se está no ambiente virtual |
| `ImportError` | Adicione `__init__.py` na pasta tests/ |
| Cobertura 0% | Verifique o parâmetro `--cov=` aponta para a pasta certa |
