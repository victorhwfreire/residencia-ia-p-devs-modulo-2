# Aula 4 — Mutation Testing e Refatoração Segura

**Data:** Quinta, 13/11/2025 · 19h–21h
**Objetivo:** Interpretar relatório mutmut, escrever testes que matam mutantes, e medir complexidade com radon.

---

## Antes da aula

1. Entre na pasta:
   ```powershell
   cd aula4
   ```

2. Instale dependências:
   ```powershell
   pip install pytest pytest-cov mutmut radon
   ```

---

## Estrutura da pasta

```
aula4/
├── exercicio/
│   ├── order_manager.py      # Codigo complexo (NAO ALTERE)
│   ├── mutmut-results.txt    # Relatorio pre-gerado
│   └── tests/
│       └── __init__.py       # Deixe vazio
└── solucao/
    └── tests/
        └── test_order_manager.py  # Voce vai criar este arquivo
```

---

## Lab passo a passo

### Passo 1 — Gerar Testes Base (10 min)

1. Gere testes para `OrderManager`:
   ```powershell
   cd ..
   python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file aula4/exercicio/order_manager.py
   ```

2. Salve em `solucao/tests/test_order_manager.py`.
3. Rode:
   ```powershell
   cd aula4
   pytest solucao/tests/test_order_manager.py -v
   pytest --cov=exercicio/order_manager solucao/tests/
   ```
   Meta: ≥ 70% branch coverage.

### Passo 2 — Analisar Mutantes Sobreviventes (15 min)

1. Abra `exercicio/mutmut-results.txt`.
2. Encontre **2 mutantes sobreviventes**.
3. Para cada um, responda:
   - Qual linha foi alterada?
   - O que a alteração significa?
   - Por que o teste atual não detectou?
4. (Opcional) Use a IA para ajudar na análise:
   ```powershell
   cd ..
   python ia_helper.py --prompt-file prompts-offline.json --key mutation_testing_mutmut
   # Cole o conteudo de mutmut-results.txt quando pedir {resultados}
   ```

### Passo 3 — Escrever Testes que Matam (20 min)

1. Para cada mutante sobrevivente, escreva 1 teste novo.
2. O teste deve **FALHAR** se o mutante for aplicado.
3. Rode `pytest` para confirmar que o novo teste passa.

### Passo 4 — Refatorar (Opcional, se sobrar tempo)

1. Extraia 1 método de `OrderManager` para uma classe menor.
2. Rode testes após **CADA** passo.
3. Verifique complexidade antes e depois:
   ```powershell
   radon cc exercicio/order_manager.py -a
   ```

---

## Critério de sucesso

- [ ] Testes passam
- [ ] Consegue explicar o que cada mutante sobrevivente revela
- [ ] 2 novos testes cobrem as falhas encontradas
- [ ] (Opcional) `radon cc` mostrou redução de complexidade

---

## Importante: NÃO rode `mutmut run` em aula

`mutmut run` em 200 LOC leva 5–15 minutos. Use o relatório pré-gerado. Se quiser experimentar em casa:
```powershell
mutmut run
mutmut results
```
