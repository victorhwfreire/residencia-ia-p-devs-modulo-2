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

3. **Escolha sua ferramenta de IA:**
   - **Claude Desktop (recomendado):** app instalado e logado.
   - **Ollama local:** Ollama rodando com `gemma3:1b` baixado.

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

**Meta:** ≥ 70% branch coverage.

#### Opção A: Claude Desktop (recomendado)

1. Abra o **Claude Desktop** em uma nova conversa.
2. Anexe o arquivo `aula4/exercicio/order_manager.py` pelo botão 📎.
3. Copie de `repo-modulo2/prompts-claude.json` o template da chave `gerar_testes_pytest_claude`.
4. Cole no chat e envie.
5. Copie a resposta de Claude e salve em `aula4/solucao/tests/test_order_manager.py`.

#### Opção B: Ollama local (legado)

```powershell
cd ..
python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file aula4/exercicio/order_manager.py
```

Salve em `aula4/solucao/tests/test_order_manager.py`.

Depois, rode os testes:

```powershell
cd aula4
pytest solucao/tests/test_order_manager.py -v
pytest --cov=exercicio/order_manager solucao/tests/
```

---

### Passo 2 — Analisar Mutantes Sobreviventes (15 min)

1. Abra `aula4/exercicio/mutmut-results.txt` no editor.
2. Encontre **2 mutantes sobreviventes**.
3. Para cada um, responda:
   - Qual linha foi alterada?
   - O que a alteração significa?
   - Por que o teste atual não detectou?

#### Opção A: Claude Desktop (recomendado para a análise)

1. Abra o **Claude Desktop** em nova conversa.
2. Copie **todo o conteúdo** de `aula4/exercicio/mutmut-results.txt`.
3. Copie de `repo-modulo2/prompts-claude.json` o template da chave `mutation_testing_mutmut_claude`.
4. Cole no chat **na ordem**: primeiro o template, depois o conteúdo do mutmut-results.txt abaixo.
5. Claude vai listar cada mutante sobrevivente com análise e teste sugerido.

#### Opção B: Ollama local (legado)

```powershell
cd ..
python ia_helper.py --prompt-file prompts-offline.json --key mutation_testing_mutmut
# Cole o conteudo de mutmut-results.txt quando pedir {resultados}
```

---

### Passo 3 — Escrever Testes que Matam (20 min)

1. Para cada mutante sobrevivente, escreva 1 teste novo.
2. O teste deve **FALHAR** se o mutante for aplicado.
3. Rode `pytest` para confirmar que o novo teste passa.

> Dica: pense no contrário — o que precisa ser verdade para que o mutante cause bug?

---

### Passo 4 — Refatorar (Opcional, se sobrar tempo)

#### Opção A: Claude Desktop

1. Em nova conversa no Claude Desktop, anexe `aula4/exercicio/order_manager.py`.
2. Copie o template da chave `refatorar_com_testes_claude` de `prompts-claude.json`.
3. Cole e envie. Claude devolve a classe refatorada + explicação do que extraiu.

#### Opção B: Ollama local (legado)

```powershell
cd ..
python ia_helper.py --prompt-file prompts-offline.json --key refatorar_com_testes --code-file aula4/exercicio/order_manager.py
```

Depois, em ambos os casos:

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

---

## Nota sobre Claude

Claude é melhor que gemma3:1b em **interpretar** relatórios de mutação — ele entende o contexto de negócio e sugere testes semanticamente relevantes. Mas ele também erra: pode sugerir um teste que não mata o mutante. **Valide sempre** rodando o teste e aplicando o mutante manualmente.
