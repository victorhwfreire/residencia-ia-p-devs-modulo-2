# Aula 2 — Prompt-as-Spec e Rules File

**Data:** Quinta, 06/11/2025 · 19h–21h
**Objetivo:** Criar um `CLAUDE.md` que padroniza a saída da IA.

---

## Antes da aula

1. Entre na pasta da aula:
   ```powershell
   cd aula2
   ```

2. Verifique que Ollama está rodando:
   ```powershell
   ollama list
   ```

---

## Estrutura da pasta

```
aula2/
├── exercicio/
│   ├── pedidos.py          # Copie o resultado_bom da Aula 1 para ca
│   └── CLAUDE.md           # Voce vai criar este arquivo
└── solucao/
    └── (resultados do teste do rules file)
```

---

## Lab passo a passo

### Passo 1 — Copie o resultado da Aula 1 (2 min)

```powershell
cp ..\aula1\solucao\resultado_bom.py exercicio\pedidos.py
```

### Passo 2 — Escreva o CLAUDE.md (20 min)

1. No arquivo `exercicio/CLAUDE.md`, escreva as 3 seções obrigatórias:
   - **Stack**: Python 3.12, pytest, sem frameworks web
   - **Convenções**: funções menores que 20 linhas, type hints obrigatórios, etc.
   - **Restrições**: não adicione dependências, não use `except:` genérico, etc.

2. Mínimo:
   - 3 regras em Convenções
   - 2 restrições

3. Use o prompt pré-calibrado para gerar um rascunho:
   ```powershell
   cd ..
   python ia_helper.py --prompt-file prompts-offline.json --key rules_file_claude_md --context "sistema de pedidos"
   ```

### Passo 3 — Teste seu Rules File (25 min)

1. Cole o conteúdo do `CLAUDE.md` no início de um prompt:
   ```powershell
   $claude = Get-Content aula2/exercicio/CLAUDE.md -Raw
   ollama run gemma3:1b "$claude

   Gere uma funcao que valida CPF."
   ```

2. Avalie: o código respeitou as regras?
3. Se não respeitou, ajuste o `CLAUDE.md` e tente de novo.

---

## Critério de sucesso

- [ ] `CLAUDE.md` com Stack, Convenções e Restrições
- [ ] Código gerado respeitou as regras na primeira tentativa
- [ ] Você identificou 1 regra que economizou repetição

---

## Dica

Mantenha o `CLAUDE.md` enxuto (máximo 30 linhas). Modelos de 1B ignoram contexto após ~2000 tokens.
