# Aula 6 — Revisão Crítica: Não Confie na IA

**Data:** Quinta, 20/11/2025 · 19h–21h
**Objetivo:** Identificar bugs e vulnerabilidades em código gerado por IA.

---

## Antes da aula

1. Entre na pasta:
   ```powershell
   cd aula6
   ```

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

### Passo 2 — Reescrever o Prompt (20 min)

1. Escolha o snippet mais problemático.
2. Reescreva o prompt que poderia ter evitado o bug.
3. Use como base:
   - As 4 perguntas (Aula 1)
   - O `CLAUDE.md` (Aula 2)
4. Teste com gemma3:1b:
   ```powershell
   cd ..
   ollama run gemma3:1b "$(Get-Content aula6/exercicio/snippets/snippet_XX.py -Raw)
   
   Reescreva este codigo seguindo estas regras: ..."
   ```
5. Documente: o prompt evitou o bug? Ou apenas gerou código diferente?

---

## Critério de sucesso

- [ ] Identificado 1 bug de segurança
- [ ] Identificado 1 bug de lógica
- [ ] Identificado 1 bug de testabilidade
- [ ] Prompt reescrito testado com gemma3:1b
- [ ] Documentado: prompt evitou ou não evitou o bug?

---

## Dica

O gemma3:1b às vezes NÃO encontra o bug no snippet. Isso é uma lição: **a IA não substitui revisão humana**.
