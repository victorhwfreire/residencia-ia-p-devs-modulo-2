# Guia de Integração — Ollama Local + gemma3:1b

**Curso:** IA para Devs (CESAR School — Turma 2026.1)  
**Motor de IA:** Ollama rodando gemma3:1b localmente  
**Requisitos mínimos:** Windows 10/11, 4 GB RAM livre, 2 GB disco, internet só para download inicial

---

## 1. Por que Ollama local?

| Problema do cloud | Como Ollama resolve |
|-------------------|---------------------|
| Copilot gratuito demora dias pra aprovar .edu | Funciona imediatamente, sem conta |
| Claude web pode ficar fora do ar | 100% offline após download |
| Dados de código corporativo vão pra nuvem | Nada sai da sua máquina |
| Custo de API em escala | Gratuito, uso ilimitado |

**Trade-off:** gemma3:1b é um modelo de 1 bilhão de parâmetros. Ele é rápido (gera código em segundos num laptop comum) mas menos "criativo" que GPT-4 ou Claude 3.5. A técnica compensa: prompts bem estruturados produzem código tão bom quanto.

---

## 2. Instalação

### Opção A: Script automático (recomendado)

Abra o PowerShell no diretório do projeto e execute:

```powershell
powershell -ExecutionPolicy Bypass -File setup.ps1
```

O script faz tudo: Python, venv, dependências, Ollama, gemma3:1b.

### Opção B: Manual

1. **Python 3.12+** — [python.org/downloads](https://python.org/downloads)
2. **Git** — [git-scm.com/download/win](https://git-scm.com/download/win)
3. **Ollama** — [ollama.com/download](https://ollama.com/download) (instale o .exe e reinicie o terminal)
4. **Baixe o modelo:**
   ```powershell
   ollama pull gemma3:1b
   ```
5. **Dependências Python:**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install pytest pytest-cov mutmut ruff radon
   ```

---

## 3. Como usar a IA no curso

### 3.1 Linha de comando (mais rápido)

```powershell
# Prompt direto
ollama run gemma3:1b "Gere uma funcao Python que valida CPF"

# Com arquivo de entrada
Get-Content meu_codigo.py | ollama run gemma3:1b "Refatore este codigo"
```

### 3.2 Via Python (ia_helper.py)

Usamos um wrapper leve para facilitar:

```powershell
python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file payment.py
```

Ou direto no código Python:

```python
from ia_helper import ask

resposta = ask("Gere testes pytest para esta funcao:\n\ndef soma(a, b): return a + b")
print(resposta)
```

### 3.3 Prompts da biblioteca offline

Cada aula tem um prompt pré-otimizado em `prompts-offline.json`. Eles já incluem:
- Contexto de stack (Python 3.12, pytest)
- Restrições explícitas
- Formato de saída definido

**Não invente prompts do zero durante o curso** — use a biblioteca. Modelos de 1B funcionam mal com instruções vagas.

---

## 4. Calibração de prompts para gemma3:1b

### O que funciona

| Técnica | Exemplo |
|---------|---------|
| Regras numeradas | `1. Use type hints. 2. Nao use print.` |
| Proibições explícitas | `Proibido: eval(), exec(), except: pass` |
| Formato de saída travado | `Responda apenas com o codigo Python.` |
| Contexto no início | `Voce é um engeniro Python senior.` |
| Um único objetivo | Peça código OU peça explicação, nunca os dois |

### O que NÃO funciona

| Técnica | Por que quebra |
|---------|----------------|
| Perguntas abertas | `"O que voce acha deste codigo?"` → resposta genérica |
| Múltiplas tarefas | `"Gere testes e depois refatore"` → faz metade de cada |
| Metáforas | `"Como um chef prepara um prato..."` → confunde o modelo |
| Contexto implícito | `"Melhore isso"` (sem definir "melhor") |
| System prompt longo | gemma3:1b ignora contexto após ~2000 tokens |

---

## 5. Troubleshooting

| Sintoma | Causa provável | Solução |
|---------|----------------|---------|
| `ollama: command not found` | PATH não atualizado | Feche e reabra o terminal, ou reinicie |
| Download trava em 50% | Conexão instável | `ollama pull gemma3:1b` de novo (resume) |
| Resposta em inglês | Prompt misturou idiomas | Escreva o prompt 100% em português ou 100% em inglês |
| Código vem sem formatação | Modelo não entendeu o formato | Adicione `Responda apenas com o codigo, sem markdown extra.` |
| Resposta muito curta / truncada | Contexto longo demais | Divida em prompts menores (máx. 1500 tokens de entrada) |
| `Error: model not found` | Nome errado | Use exatamente `gemma3:1b` (com o : ) |
| CPU a 100% por minutos | Primeira inferência após instalação | Normal; depois da primeira fica mais rápido |
| Ollama não responde na rede | Firewall bloqueando porta 11434 | `ollama serve` precisa da porta 11434 aberta localmente |

---

## 6. Segurança e privacidade

- **Zero dados na nuvem:** tudo roda local.
- **Modelo open weights:** Google liberou os pesos do Gemma 3. Não há API key para vazar.
- **Isolamento por projeto:** cada aluno roda seu próprio Ollama; não há servidor compartilhado.

---

## 7. Limitações conhecidas do gemma3:1b

1. **Não sabe bibliotecas muito novas.** Se você pedir "use Pydantic v2 features", ele pode inventar APIs. Sempre valide código gerado.
2. **Contexto curto.** ~2000 tokens efetivos. Não cole um arquivo de 500 linhas inteiro; cole a função relevante (máx. 50 linhas).
3. **Sem memória entre chamadas.** Cada `ollama run` é uma conversa nova. Use o wrapper Python para manter contexto se necessário.
4. **Inglês é ligeiramente melhor que português.** Se um prompt em português falhar, tente em inglês com as mesmas regras.

---

## 8. Comparação rápida: gemma3:1b vs. Copilot / Claude

| Critério | gemma3:1b local | Copilot | Claude web |
|----------|-----------------|---------|------------|
| Custo | Grátis | Grátis (estudante) | Grátis (limitado) |
| Setup | 10 min, 800 MB | Dias de verificação .edu | Conta + verificação SMS |
| Offline | Sim | Não | Não |
| Velocidade | 10-30 tokens/seg (CPU) | Instantâneo | Instantâneo |
| Qualidade de código | Boa com prompt bom | Excelente | Excelente |
| Segurança de dados | Total | Média (MS/GitHub) | Média (Anthropic) |
| Melhor para | Workflow diário, dados sensíveis | Projetos grandes, contexto longo | Raciocínio complexo |

---

## 9. Referências

- [Ollama Documentation](https://github.com/ollama/ollama/blob/main/README.md)
- [Gemma 3 Model Card](https://ai.google.dev/gemma)
- [Prompt Engineering para Modelos Pequenos — arXiv:2405.002052](https://arxiv.org/abs/2405.00205)

---

*Documento versionado. Revisado pelo LLM Council (31/05/2026).*
