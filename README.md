# IA para Devs — Módulo 2: Aplicação da IA no Ciclo de Desenvolvimento

**Curso:** IA para Devs (CESAR School — Turma 2026.1)  
**Carga Horária:** 12 horas (6 aulas de 2h)  
**Linguagem:** Python 3.12  
**IA Local:** Ollama + gemma3:1b (~800 MB)  
**Coordenação:** Mácio Arruda · Facilitadores: Jamisson Freitas, Leonardo Neri, Fernando Baptistella

---

## O que você vai aprender neste módulo

1. **Prompt Técnico** — escrever prompts que a IA entende na primeira tentativa
2. **Prompt-as-Spec** — transformar o prompt em uma especificação técnica reutilizável
3. **Testes Reais** — gerar testes que validam comportamento, não apenas cobertura
4. **Mutation Testing** — descobrir se seus testes realmente detectam bugs
5. **Documentação** — produzir README e docstrings que outro dev consegue usar
6. **Revisão Crítica** — identificar bugs e vulnerabilidades em código gerado por IA

**Foco:** workflow prático que você replica na segunda-feira no trabalho.

---

## Estrutura do repositório

```
repo-modulo2/
├── README.md                   # <- você está aqui
├── setup.ps1                   # script de instalação automática (Windows)
├── requirements.txt            # dependências Python
├── prompts-offline.json        # prompts pré-calibrados para gemma3:1b
├── ia_helper.py               # wrapper Python para chamar Ollama
├── ollama-integration.md      # guia completo de uso da IA local
│
├── aula1/                      # Prompt Técnico que Funciona
│   ├── README.md
│   ├── exercicio/pedidos.py    # código legado (NAO ALTERE)
│   └── solucao/               # (seus resultados)
│
├── aula2/                      # Prompt-as-Spec e Rules File
│   ├── README.md
│   ├── exercicio/pedidos.py   # copie o resultado da aula1
│   └── solucao/               # (seu CLAUDE.md + testes)
│
├── aula3/                      # Gerar Testes que Realmente Testam
│   ├── README.md
│   ├── exercicio/pedidos.py   # código melhorado (com type hints)
│   └── solucao/tests/         # (seus testes pytest)
│
├── aula4/                      # Mutation Testing e Refatoração
│   ├── README.md
│   ├── exercicio/order_manager.py      # código complexo
│   ├── exercicio/mutmut-results.txt  # relatório pré-gerado
│   └── solucao/tests/         # (testes + refatoração)
│
├── aula5/                      # Documentação que Alguém Vai Ler
│   ├── README.md
│   ├── exercicio/order_manager.py   # copie da aula4
│   └── solucao/               # (README.md + docstrings)
│
├── aula6/                      # Revisão Crítica
│   ├── README.md
│   ├── exercicio/snippets/    # 4 snippets com bugs
│   └── solucao/               # (anotações + prompts reescritos)
│
└── projeto/                    # Projeto Prático
    ├── README.md              # especificação completa do projeto
    └── entregas/              # (seus 6 entregáveis)
```

---

## Como começar — passo a passo absoluto

### Passo 0: Pré-requisitos

Antes de tudo, verifique se seu computador tem:

- [ ] **Windows 10 ou 11**
- [ ] **Python 3.12+** instalado → [python.org/downloads](https://python.org/downloads)
- [ ] **Git** instalado → [git-scm.com/download/win](https://git-scm.com/download/win)
- [ ] **4 GB de RAM livre** (gemma3:1b roda em CPU, não precisa de GPU)
- [ ] **2 GB de espaço em disco** (para Ollama + modelo)
- [ ] **Conexão com internet** (só para o download inicial)

Verifique no terminal:

```powershell
python --version    # deve mostrar 3.12.x ou superior
pip --version      # deve funcionar
git --version      # deve mostrar uma versão
```

Se algum comando falhar, instale antes de continuar.

---

### Passo 1: Clonar o repositório

```powershell
# Abra o PowerShell (tecla Windows, digite "PowerShell", Enter)
# Navegue para a pasta onde quer trabalhar, ex:
cd C:\Users\%USERNAME%\Documents

# Clone o repositório
git clone <URL_DO_REPO_FORNECIDO_PELO_FACILITADOR>
cd repo-modulo2
```

**Importante:** mantenha esta pasta aberta no Explorador de Arquivos durante todo o curso. Todos os comandos são executados dentro dela.

---

### Passo 2: Instalar tudo automaticamente (recomendado)

```powershell
# No PowerShell, dentro da pasta repo-modulo2:
powershell -ExecutionPolicy Bypass -File setup.ps1
```

O que o `setup.ps1` faz:
1. Verifica se Python 3.12+ está instalado
2. Cria ambiente virtual `.venv/`
3. Instala pytest, pytest-cov, mutmut, Ruff, radon
4. Verifica/instala Ollama
5. Baixa gemma3:1b (~800 MB)
6. Testa a inferência local

**Tempo estimado:** 10–30 minutos (depende da conexão para baixar gemma3:1b).

---

### Passo 3: Instalar manualmente (se o automático falhar)

Se o `setup.ps1` der erro, execute passo a passo:

```powershell
# 1. Criar ambiente virtual
python -m venv .venv

# 2. Ativar (PowerShell)
.venv\Scripts\Activate.ps1

# 3. Instalar dependências Python
pip install -r requirements.txt

# 4. Instalar Ollama
# Baixe em https://ollama.com/download e execute o .exe
# Feche e reabra o terminal depois

# 5. Baixar modelo
ollama pull gemma3:1b

# 6. Verificar
pytest --version
ruff --version
radon --version
ollama list
```

---

### Passo 4: Testar a IA local

```powershell
# Teste rápido
ollama run gemma3:1b "Responda apenas: funcionando"

# Deve retornar: funcionando (ou algo próximo)
```

Se funcionar, sua IA local está pronta. Nada mais precisa de internet.

---

### Passo 5: Entender as ferramentas

| Ferramenta | Para que serve | Como usar |
|-----------|----------------|-----------|
| `ollama run gemma3:1b` | Chamar a IA local | `ollama run gemma3:1b "seu prompt"` |
| `ia_helper.py` | Wrapper Python para Ollama | `python ia_helper.py --prompt-file prompts-offline.json --key NOME_DO_PROMPT` |
| `pytest` | Rodar testes | `pytest tests/ -v` |
| `pytest --cov` | Medir cobertura | `pytest --cov=meu_modulo tests/` |
| `mutmut` | Mutation testing | `mutmut run` depois `mutmut results` |
| `radon cc` | Medir complexidade | `radon cc . -a` |
| `ruff` | Lint e formatação | `ruff check .` |

---

## Como usar a IA local em cada aula

A partir da **Aula 3**, os labs podem ser feitos com **Claude Desktop** (caminho recomendado) ou com **Ollama local** (caminho legado). Escolha antes da aula.

---

## Claude Desktop (alternativa ao Ollama)

**Pré-requisitos:**
- [ ] **Claude Desktop** instalado → [claude.com/download](https://claude.com/download)
- [ ] Conta Anthropic ativa e logado no app
- [ ] Conexão à internet (Claude Desktop é app em nuvem, não roda local)

**Fluxo de uso em 3 passos:**
1. Abra o **Claude Desktop** e clique em nova conversa.
2. Clique no botão de anexo (📎) e selecione o arquivo `.py` alvo. O código aparece com syntax highlighting.
3. Copie o template da chave desejada de `prompts-claude.json` (navegue até o arquivo no seu editor) e cole no chat. Envie.

Quando Claude responder, copie o código gerado e cole no seu editor / arquivo de testes / README.

**Tabela comparativa rápida: Claude Desktop vs Ollama local**

| Critério | Claude Desktop | Ollama + gemma3:1b |
|----------|----------------|---------------------|
| Qualidade de código | Excelente | Boa (com prompt bom) |
| Setup inicial | 5 min (instalar app + login) | 10–30 min (Python, Ollama, modelo ~800 MB) |
| Funciona offline | Não | Sim |
| Custo | Plano free com limites | 100% gratuito |
| Privacidade | Código vai para a nuvem Anthropic | 100% local |
| Privacidade de dados corporativos | Não usar com dados sensíveis | Ideal |
| Contexto máximo | ~200K tokens (plano Pro) | ~2K tokens efetivos |
| Velocidade | Instantâneo | 10-30 tokens/seg (CPU) |

**Quando escolher cada um:**
- **Claude Desktop (recomendado para o curso):** setup rápido, qualidade alta, melhor para aprender.
- **Ollama local:** se você trabalha com código que não pode sair da sua máquina (LGPD, dados sensíveis, NDA).

**Limites do Claude Desktop (plano free):** ~3-4K tokens de entrada por mensagem. Para os arquivos deste curso (todos abaixo de 200 linhas), isso é suficiente. Se você atingir o limite, divida o arquivo em partes menores e peça uma seção por vez.

**Biblioteca de prompts:** `prompts-claude.json` tem 6 chaves pré-calibradas:
- `gerar_testes_pytest_claude` (aula 3)
- `mutation_testing_mutmut_claude` (aula 4)
- `refatorar_com_testes_claude` (aula 4)
- `gerar_docstring_google_claude` (aula 5)
- `gerar_readme_claude` (aula 5)
- `revisao_critica_codigo_claude` (aula 6)

As aulas 1 e 2 continuam usando apenas Ollama local (são sobre como escrever prompts — você precisa de um modelo de 1B para ver as limitações). A partir da **Aula 3**, cada lab tem as duas opções claramente identificadas.

---

### Opção 1: ia_helper.py (recomendado)

Cada aula tem prompts pré-calibrados em `prompts-offline.json`. Eles já incluem:
- Contexto de stack (Python 3.12, pytest)
- Restrições explícitas
- Formato de saída definido

```powershell
# Exemplo Aula 1: prompt framework
cd C:\Users\%USERNAME%\Documents\repo-modulo2
python ia_helper.py --prompt-file prompts-offline.json --key prompt_framework_4_perguntas --code-file aula1/exercicio/pedidos.py

# Exemplo Aula 3: gerar testes
python ia_helper.py --prompt-file prompts-offline.json --key gerar_testes_pytest --code-file aula3/exercicio/pedidos.py

# Exemplo Aula 5: gerar README
python ia_helper.py --prompt-file prompts-offline.json --key gerar_readme --context "OrderManager refatorado, pytest"
```

### Opção 2: linha de comando direta

```powershell
# Prompt direto
ollama run gemma3:1b "Gere uma funcao Python que valida CPF"

# Com arquivo
Get-Content aula1/exercicio/pedidos.py | ollama run gemma3:1b "Melhore este codigo"
```

### Calibração para gemma3:1b

**Funciona:** regras numeradas, proibições explícitas, formato de saída travado, um único objetivo.

**Não funciona:** perguntas abertas, múltiplas tarefas, metáforas, contexto implícito.

Veja `ollama-integration.md` para o guia completo.

---

## Passo a passo de cada aula

Cada aula tem seu próprio README com instruções detalhadas. Clique para abrir:

| Aula | Tema | Arquivo |
|------|------|---------|
| **Aula 1** | Prompt Técnico que Funciona | [`aula1/README.md`](aula1/README.md) |
| **Aula 2** | Prompt-as-Spec e Rules File | [`aula2/README.md`](aula2/README.md) |
| **Aula 3** | Gerar Testes que Realmente Testam | [`aula3/README.md`](aula3/README.md) |
| **Aula 4** | Mutation Testing e Refatoração | [`aula4/README.md`](aula4/README.md) |
| **Aula 5** | Documentação que Alguém Vai Ler | [`aula5/README.md`](aula5/README.md) |
| **Aula 6** | Revisão Crítica | [`aula6/README.md`](aula6/README.md) |
| **Projeto** | Refatoração Assistida por IA | [`projeto/README.md`](projeto/README.md) |

---

## Evolução das práticas

As aulas são projetadas como uma **cadeia**: cada uma constrói sobre a anterior.

```
Aula 1: Voce recebe codigo legado
         -> Usa IA para melhorar com prompt tecnico
         -> Salva resultado em solucao/

Aula 2: Copia o codigo melhorado da Aula 1
         -> Cria CLAUDE.md (rules file)
         -> Testa se a IA respeita as regras

Aula 3: Usa o codigo melhorado da Aula 1 (ja com type hints)
         -> Gera testes pytest com 4 tipos
         -> Mede cobertura
         -> Caca testes "fakes"

Aula 4: Recebe OrderManager (codigo complexo, 200 LOC)
         -> Gera testes (meta: 70% coverage)
         -> Analisa mutmut-results.txt pre-gerado
         -> Escreve testes que matam mutantes
         -> (Opcional) Refatora reduzindo complexidade

Aula 5: Copia OrderManager da Aula 4 (refatorado ou nao)
         -> Gera README com quick start
         -> Valida: outro dev consegue rodar?
         -> Gera docstrings formato Google

Aula 6: Recebe 4 snippets com bugs
         -> Aplica checklist de 7 itens
         -> Reescreve prompt para evitar o bug
         -> Testa: o novo prompt evita o bug?

Projeto: Aplica TUDO em um codebase legado de 250 LOC
         -> Testes, mutmut, refatoracao, README, CLAUDE.md
         -> Relatorio critico sobre o que a IA acertou e errou
```

---

## Troubleshooting

| Sintoma | Causa provável | Solução |
|---------|----------------|---------|
| `ollama: command not found` | PATH não atualizado | Feche e reabra o terminal, ou reinicie |
| `Error: model not found` | gemma3:1b não baixou | `ollama pull gemma3:1b` de novo |
| `ia_helper.py` falha com `ConnectionError` | Ollama não está rodando | Execute `ollama serve` em outro terminal |
| Resposta muito curta / truncada | Contexto longo demais | Divida o código em partes menores |
| Resposta em inglês | Prompt misturou idiomas | Escreva 100% em português ou 100% em inglês |
| `pytest` não encontra testes | Falta `__init__.py` | Crie `tests/__init__.py` vazio |
| `ModuleNotFoundError` | Fora do ambiente virtual | Execute `.venv\Scripts\Activate.ps1` |
| `mutmut run` trava | Normal em 200 LOC | Use o relatório pré-gerado em aula. Rode em casa. |
| Cobertura 0% | `--cov=` aponta para pasta errada | Verifique o caminho: `pytest --cov=aula3.exercicio tests/` |

Para mais problemas, veja [`ollama-integration.md`](ollama-integration.md).

---

## Stack completa

Tudo gratuito e open-source:

| Ferramenta | Versão | Uso |
|-----------|--------|-----|
| Python | 3.12+ | Linguagem |
| pytest | 8.3.3 | Testes |
| pytest-cov | 5.0.0 | Cobertura |
| mutmut | 2.5.1 | Mutation testing |
| Ruff | 0.6.8 | Lint e formatação |
| radon | 6.0.1 | Complexidade ciclomática |
| Ollama | latest | Motor de IA local |
| gemma3:1b | latest | Modelo de linguagem local |

**Não usamos:** Docker, Testcontainers, Continue.dev, Diffblue, Qodo Gen, Stryker, Keploy, Tusk.

---

## Comunicação

- **Slack:** `#modulo2-ia-para-devs`
- **Email:** facilitadores@cesar.school
- **Dúvidas técnicas:** abra uma issue no repositório

---

*Documento versionado v2.1. Revisado pelo LLM Council (31/05/2026).*
