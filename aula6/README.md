# Aula 6 — Revisão Crítica: Não Confie na IA

**Data:** Quinta, 20/11/2025 · 19h–21h
**Objetivo:** Identificar bugs e vulnerabilidades em código gerado por IA.

---

## Antes da aula

1. Entre na pasta:
   ```powershell
   cd aula6
   ```

2. **Escolha sua ferramenta de IA:**
   - **Claude Desktop (recomendado):** app instalado e logado.
   - **Ollama local:** Ollama rodando com `gemma3:1b`.

---

## Estrutura da pasta

```
aula6/
├── exercicio/
│   └── snippets/
│       ├── snippet_01.py     # Bug de seguranca
│       ├── snippet_02.py     # Bug de logica + falha silenciosa
│       ├── snippet_03.py     # Testabilidade ruim
│       └── snippet_04.py     # Teste falso + SQL injection
└── solucao/
    └── (suas anotacoes vao aqui)
```

---

## Lab passo a passo

### Passo 1 — Aplicar o Checklist (25 min)

1. Em duplas, pegue os 4 snippets.
2. Aplique os 7 itens do checklist em cada um:
   - [ ] Nenhum `eval()`, `exec()`, `pickle.loads()` em input externo
   - [ ] Entradas validadas (type hints + guard clauses)
   - [ ] Não há secrets no código
   - [ ] Queries parametrizadas
   - [ ] Testes falham se comportamento mudar?
   - [ ] Cada `try` captura exceção específica
   - [ ] Você consegue explicar cada linha?

3. Marque o que encontrou:
   - Categoria: segurança, lógica, testabilidade
   - Descrição do bug
   - Como corrigir

---

### Passo 2 — Reescrever o Prompt (20 min)

1. Escolha o snippet mais problemático.
2. Reescreva o prompt que poderia ter evitado o bug.
3. Use como base:
   - As 4 perguntas (Aula 1)
   - O `CLAUDE.md` (Aula 2)
4. Teste o novo prompt.

#### Opção A: Claude Desktop (recomendado)

1. Abra o **Claude Desktop** em nova conversa.
2. **Cole o conteúdo do snippet** no chat (snippets são pequenos, ~20 linhas cada).
3. Em seguida, **cole o prompt reescrito** que você montou.
4. Veja o que Claude gera. Compare com o snippet original.
5. Opcional: depois, use o prompt pré-calibrado para revisão:
   - Copie de `repo-modulo2/prompts-claude.json` o template da chave `revisao_critica_codigo_claude`.
   - Em nova conversa, anexe o snippet (📎) e cole o template.
   - Compare o que Claude acha com o que você achou no Passo 1.

5. Documente: o prompt evitou o bug? Ou apenas gerou código diferente?

#### Opção B: Ollama local (legado)

```powershell
cd ..
ollama run gemma3:1b "$(Get-Content aula6/exercicio/snippets/snippet_XX.py -Raw)

Reescreva este codigo seguindo estas regras: ..."
```

Ou use o prompt pré-calibrado:
```powershell
python ia_helper.py --prompt-file prompts-offline.json --key revisao_critica_codigo --code-file snippet.py
```

---

## Critério de sucesso

- [ ] Identificado 1 bug de segurança
- [ ] Identificado 1 bug de lógica
- [ ] Identificado 1 bug de testabilidade
- [ ] Prompt reescrito testado com Claude Desktop
- [ ] Documentado: prompt evitou ou não evitou o bug?

---

## Dica

Claude raramente erra de forma tão grosseira quanto `gemma3:1b` (que pode não detectar o `eval()` no snippet 1), mas **erra de formas mais sutis**: imports desnecessários, lógica defensiva em excesso, simplificação que esconde uma branch. **A revisão humana continua sendo o gargalo, não o modelo** — você precisa ler cada linha e perguntar "isso faz sentido?", independente do modelo.
