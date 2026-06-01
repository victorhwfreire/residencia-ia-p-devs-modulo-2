# Aula 1 — Prompt Técnico que Funciona

**Data:** Terça, 04/11/2025 · 19h–21h
**Objetivo:** Aprender a transformar prompts vagos em prompts técnicos que produzem código rodável.

---

## Antes da aula

1. Clone o repositório:
   ```powershell
   git clone <URL_DO_REPO>
   cd repo-modulo2
   ```

2. Ative o ambiente virtual:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Verifique que Ollama está rodando:
   ```powershell
   ollama list
   # Deve mostrar gemma3:1b
   ```

---

## Estrutura da pasta

```
aula1/
├── exercicio/
│   └── pedidos.py          # Codigo legado - NAO ALTERE
└── solucao/
    └── (seu resultado vai aqui)
```

---

## Lab passo a passo

### Passo 1 — Prompt Vago / Zero-shot (15 min)

1. Abra `exercicio/pedidos.py` e leia as 4 funções.
2. Escreva UM prompt de uma linha pedindo para melhorar o código (**zero-shot**).
3. Execute no terminal:
   ```powershell
   ollama run gemma3:1b "melhore este codigo: $(Get-Content aula1/exercicio/pedidos.py -Raw)"
   ```
   Ou use o helper:
   ```powershell
   python ia_helper.py "melhore este codigo" --code-file aula1/exercicio/pedidos.py
   ```
4. Salve o resultado em `solucao/resultado_vago.py`.

### Passo 2 — Template Estruturado (30 min)

1. Use o prompt pré-calibrado, que combina **Role + Template + Chain-of-thought**:
   ```powershell
   python ia_helper.py --prompt-file prompts-offline.json --key prompt_framework_4_perguntas --code-file aula1/exercicio/pedidos.py
   ```
2. Ou escreva manualmente aplicando o template das 4 perguntas:
   - **Role:** "Você é um engenheiro Python sênior"
   - **1. Stack:** Qual a stack?
   - **2. Regras:** Quais as regras?
   - **3. Tarefa:** O que exatamente fazer?
   - **4. Proibições:** O que NÃO fazer?
   - **Chain-of-thought:** "Pense passo a passo antes de escrever"
3. Salve o resultado em `solucao/resultado_bom.py`.

### Passo 3 — Compare

Abra os dois arquivos lado a lado e responda:
- O código do prompt bom roda sem alterações?
- Quais regras do projeto ele respeitou?
- O que o prompt vago deixou ambíguo?

---

## Critério de sucesso

- [ ] `resultado_vago.py` salvo
- [ ] `resultado_bom.py` salvo
- [ ] O código bom tem type hints, nomes descritivos e docstrings
- [ ] Você consegue explicar a diferença entre zero-shot e template estruturado
- [ ] Você identifica qual tipo de prompt (Role, Few-shot, Chain-of-thought, Template) foi usado em cada parte do prompt pré-calibrado

---

## Se der erro

| Erro | Solução |
|------|---------|
| `ollama: command not found` | Feche e reabra o terminal |
| `ia_helper.py` não encontra o arquivo | Verifique se está na pasta raiz (`repo-modulo2/`) |
| Resposta em inglês | Escreva o prompt 100% em português |
| Código vem sem formatação | Adicione ao prompt: "Responda apenas com o código Python" |
