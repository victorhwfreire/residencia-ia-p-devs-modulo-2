# Projeto Prático — Refatoração Assistida por IA

**Prazo:** 10 dias corridos (até 02/12/2025)
**Entrega:** Pasta `projeto/entregas/` no repositório

---

## Descrição

Você recebe um codebase legado Python (~250 LOC) com:
- Baixa cobertura de testes (< 20%)
- Documentação inexistente
- Alta complexidade ciclomática (média > 8)
- Código duplicado

Seu objetivo: refatorar usando IA como assistente, mas mantendo o controle humano em cada decisão.

---

## Entregáveis e pesos

| # | Entregável | Como comprovar | Peso |
|---|-----------|----------------|------|
| 1 | Suite de testes pytest com ≥ 70% branch coverage | `pytest --cov` output | 25% |
| 2 | Relatório mutmut: rodar e interpretar mutantes | `mutmut results` + interpretação em texto | 15% |
| 3 | Refatoração com redução de complexidade ciclomática | `radon cc` antes e depois | 20% |
| 4 | README com quick start funcional | Outro aluno consegue rodar | 15% |
| 5 | `CLAUDE.md` documentando convenções | Arquivo markdown | 10% |
| 6 | Relatório crítico (½ página) | Texto no repositório | 15% |

---

## Critérios de avaliação detalhados

### 1. Testes (25%)
- Cobertura ≥ 70% de branch
- Pelo menos 1 teste de borda e 1 de erro
- Testes "fakes" descontam pontos

### 2. Mutmut (15%)
- Não precisa matar todos os mutantes
- Explicar o que 3+ mutantes sobreviventes revelam sobre os testes

### 3. Refatoração (20%)
- Complexidade ciclomática reduziu (comprovar com `radon cc -a`)
- API pública inalterada
- Testes continuam passando

### 4. README (15%)
- Quick start funciona em < 5 min
- Dependências corretas
- Outro aluno consegue rodar

### 5. CLAUDE.md (10%)
- Cobre Stack, Convenções, Restrições
- Alinhado com o código entregue

### 6. Relatório crítico (15%)
- Específico: cita exemplos concretos de acertos e erros da IA
- Mostra reflexão, não apenas elogio
- Máximo ½ página A4

---

## Passo a passo sugerido

### Dia 1–2: Setup
- [ ] Clone o repositório
- [ ] Crie branch `projeto`
- [ ] Copie o código base para `projeto/entregas/`
- [ ] Rode `radon cc` e salve o resultado como `complexidade_antes.txt`

### Dia 3–4: Testes
- [ ] Gere testes com gemma3:1b usando `gerar_testes_pytest`
- [ ] Revise e corrija testes fakes
- [ ] Meta: ≥ 70% coverage

### Dia 5–6: Refatoração
- [ ] Use `refatorar_com_testes` para gerar rascunhos
- [ ] Revise cada mudança
- [ ] Rode `pytest` após cada passo
- [ ] Rode `radon cc` e salve `complexidade_depois.txt`

### Dia 7–8: Documentação
- [ ] Gere README com `gerar_readme`
- [ ] Valide o quick start
- [ ] Gere docstrings com `gerar_docstring_google`
- [ ] Escreva o `CLAUDE.md`

### Dia 9: Revisão
- [ ] Rode `mutmut run`
- [ ] Interprete os resultados
- [ ] Aplique o checklist de 7 itens no código final
- [ ] Escreva o relatório crítico

### Dia 10: Entrega
- [ ] Commit e push na branch `projeto`
- [ ] Verifique: tudo está no diretório `projeto/entregas/`?

---

## Formato do relatório crítico

```markdown
# Relatório Crítico — [Seu Nome]

## O que a IA acertou
- Exemplo 1: ...
- Exemplo 2: ...

## O que a IA errou
- Exemplo 1: ...
- Exemplo 2: ...

## O que eu precisei fazer manualmente
- ...

## Lição principal
- ...
```

---

## Dúvidas?

- Slack do curso: `#modulo2-ia-para-devs`
- Email: facilitadores@cesar.school
