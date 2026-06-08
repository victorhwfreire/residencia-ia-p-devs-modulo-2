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

3. **Escolha sua ferramenta de IA** (decida antes da aula):
   - **Claude Desktop (recomendado):** app instalado, login feito, conta Anthropic ativa. Não precisa de mais nada.
   - **Ollama local:** Ollama rodando e modelo `gemma3:1b` baixado. Use `prompts-offline.json` via `ia_helper.py`.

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

#### Opção A: Claude Desktop (recomendado)

1. Abra o **Claude Desktop** (já logado na sua conta Anthropic).
2. Clique em **nova conversa** (botão `+` ou `New chat`).
3. No botão de anexo (📎 clipe de papel), selecione o arquivo `aula3/exercicio/pedidos.py`. O Claude vai ver o código com syntax highlighting.
4. Abra `repo-modulo2/prompts-claude.json` e copie o template da chave `gerar_testes_pytest_claude`.
5. Cole no chat e envie.
6. Claude vai responder com uma breve explicação + o código pytest. Copie o código e cole em `aula3/solucao/tests/test_pedidos.py`.

#### Opção B: Ollama local (legado)

```powershell
cd ..
python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file aula3/exercicio/pedidos.py
```

Cole o resultado em `aula3/solucao/tests/test_pedidos.py`.

---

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

---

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

## Nota sobre Claude

Claude geralmente gera testes de boa qualidade por padrão — a regra anti-fake (item 2 do prompt) existe para os casos onde ele produz `assert is not None` em funções que retornam sempre algo concreto. **Leia cada teste gerado** e rode mentalmente: "se eu mudar o comportamento, esse teste falha?" Se a resposta for não, é fake.

---

## Se der erro

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError` | Verifique se está no ambiente virtual |
| `ImportError` | Adicione `__init__.py` na pasta tests/ |
| Cobertura 0% | Verifique se o parâmetro `--cov=` aponta para a pasta certa |
| Claude Desktop não anexa | Verifique se clicou no botão 📎 e não arrastou o arquivo (arrastar às vezes falha em Windows) |
| Resposta de Claude em inglês | Adicione ao final do prompt: "Responda em português." |
