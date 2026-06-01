# Aula 5 — Documentação que Alguém Vai Ler

**Data:** Terça, 18/11/2025 · 19h–21h
**Objetivo:** Gerar README e docstrings de qualidade com IA.

---

## Antes da aula

1. Entre na pasta:
   ```powershell
   cd aula5
   ```

2. Copie o código refatorado da Aula 4 (se refatorou):
   ```powershell
   cp ..\aula4\exercicio\order_manager.py exercicio\
   ```

---

## Estrutura da pasta

```
aula5/
├── exercicio/
│   └── order_manager.py      # Copie da aula4 ou use o original
└── solucao/
    ├── README.md             # Voce vai criar este arquivo
    └── CLAUDE.md             # (reaproveite da aula 2)
```

---

## Lab passo a passo

### Passo 1 — Gerar README com IA (20 min)

1. Use o prompt pré-calibrado:
   ```powershell
   cd ..
   python ia_helper.py --prompt-file prompts-offline.json --key gerar_readme --context "OrderManager refatorado, pytest, Python 3.12"
   ```

2. Salve em `solucao/README.md`.
3. Revise:
   - Quick start funciona em < 5 min?
   - Dependências estão corretas?
   - Comando para rodar testes está certo?

### Passo 2 — Validar Quick Start (15 min)

1. Simule ser outro desenvolvedor:
   ```powershell
   cd solucao
   # Siga o README passo a passo
   ```
2. Registre onde o README falhou ou ficou ambíguo.
3. Corrija o README manualmente.

### Passo 3 — Gerar Docstrings (10 min)

1. Use o prompt pré-calibrado para cada função pública:
   ```powershell
   cd ..
   python ia_helper.py --prompt-file prompts-offline.json --key gerar_docstring_google --code-file aula5/exercicio/order_manager.py
   ```

2. Verifique:
   - Formato Google (Args, Returns, Raises)
   - Example é executável (copiar e colar funciona)
3. Cole as docstrings no código.

---

## Critério de sucesso

- [ ] README tem quick start funcional (< 5 min)
- [ ] Outro aluno consegue clonar, instalar e rodar
- [ ] Docstrings no formato Google com Args, Returns, Raises
- [ ] Exemplos de uso são executáveis

---

## Dica

Se o README gerado pela IA tiver dependências que não existem no projeto (ex: `flask`, `django`), remova. A IA inventa dependências com frequência.
