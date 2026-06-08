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

3. **Escolha sua ferramenta de IA:**
   - **Claude Desktop (recomendado):** app instalado e logado.
   - **Ollama local:** Ollama rodando com `gemma3:1b`.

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

#### Opção A: Claude Desktop (recomendado)

1. Abra o **Claude Desktop** em nova conversa.
2. Copie de `repo-modulo2/prompts-claude.json` o template da chave `gerar_readme_claude`.
3. Cole no chat e, na linha `[cole aqui uma frase descrevendo...]`, digite o contexto do projeto, por exemplo:
   ```
   OrderManager refatorado: gerencia pedidos com descontos por regiao (Norte/Sul/Sudeste/NE/CO), taxas por estado, validacoes de itens. Python 3.12, pytest.
   ```
4. Envie. Claude devolve o README completo.
5. Salve em `aula5/solucao/README.md`.
6. Revise:
   - Quick start funciona em < 5 min?
   - Dependências estão corretas?
   - Comando para rodar testes está certo?

#### Opção B: Ollama local (legado)

```powershell
cd ..
python ia_helper.py --prompt-file prompts-offline.json --key gerar_readme --context "OrderManager refatorado, pytest, Python 3.12"
```

Salve em `aula5/solucao/README.md`.

---

### Passo 2 — Validar Quick Start (15 min)

1. Simule ser outro desenvolvedor:
   ```powershell
   cd solucao
   # Siga o README passo a passo
   ```
2. Registre onde o README falhou ou ficou ambíguo.
3. Corrija o README manualmente.

---

### Passo 3 — Gerar Docstrings (10 min)

#### Opção A: Claude Desktop (recomendado)

1. Abra o **Claude Desktop** em nova conversa.
2. Anexe o arquivo `aula5/exercicio/order_manager.py` pelo botão 📎.
3. Copie de `repo-modulo2/prompts-claude.json` o template da chave `gerar_docstring_google_claude`.
4. Cole no chat e envie.
5. Claude devolve o arquivo completo com as docstrings inseridas. Salve por cima do `order_manager.py` (faça backup antes).
6. Verifique:
   - Formato Google (Args, Returns, Raises)?
   - Examples são executáveis (copiar e colar funciona)?

#### Opção B: Ollama local (legado)

```powershell
cd ..
python ia_helper.py --prompt-file prompts-offline.json --key gerar_docstring_google --code-file aula5/exercicio/order_manager.py
```

Cole as docstrings no código.

---

## Critério de sucesso

- [ ] README tem quick start funcional (< 5 min)
- [ ] Outro aluno consegue clonar, instalar e rodar
- [ ] Docstrings no formato Google com Args, Returns, Raises
- [ ] Exemplos de uso são executáveis

---

## Dica

Se o README gerado pela IA tiver dependências que não existem no projeto (ex: `flask`, `django`), remova. Claude inventa menos dependências que gemma3:1b, mas ainda pode alucinar — valide `requirements.txt` antes de commitar.
