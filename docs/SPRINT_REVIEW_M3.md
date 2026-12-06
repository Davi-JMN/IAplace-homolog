# Sprint Review & Retrospectiva — Módulo 3 (IAplace)

* **Projeto:** IAplace
* **Repositório:** `cemig-02` (`gps-projetos-integradores`)
* **Milestone:** Módulo 3: Execução Ágil e CI/CD
* **Período da Sprint:** 20/10/2026 a 16/11/2026
* **Data da Review:** 16/11/2026
* **Participantes:** Davi José Miranda (`@DaviJ`), João Vitor Marques (`@joao`), Samuel Brum (`@Sam`)

---

## 1. Objetivo da Sprint (Sprint Goal)
Evoluir o *IAplace* de um protótipo de terminal para uma aplicação web interativa completa em Streamlit, operando de ponta a ponta no fluxo priorizado do MVP (Sintaxe e Lógica Básica), com automação de qualidade (`lint`), testes de regressão isolados via *mocks* no GitLab CI/CD e rastreabilidade ágil completa.

---

## 2. Registro de Entregas (Incremento do Produto)

Abaixo está as entregas vinculadas à Milestone 3, organizadas pelas três frentes de avaliação:

### Frente 1: Interface Funcional e Integração de Ponta a Ponta
| Issue | Pacote EAP | Entrega | Responsável | Status |
| :--- | :--- | :--- | :--- | :--- |
| `#7` | `1.1.2` | Área de Chat e Input do Usuário (`st.chat_message` e `st.chat_input`) | `@joao` | Concluído |
| `#8` | `1.1.3` | Gerenciamento de `st.session_state` para persistência do histórico da sessão | `@DaviJ` | Concluído |
| `#9` | `1.3.2` | Montagem do Payload de Contexto e integração entre Frontend e API Gemini | `@Sam` | Concluído |
| `#10` | `1.2.2` | Módulo Pedagógico: Sintaxe e Lógica Básica (regras socráticas) | `@Sam` | Concluído |

### Frente 2: Automação CI/CD no GitLab (`.gitlab-ci.yml`)
| Issue | Pacote EAP | Entrega | Responsável | Status |
| :--- | :--- | :--- | :--- | :--- |
| `#11` | `1.4.2` | Estrutura base do pipeline CI/CD e suíte de testes unitários | `@DaviJ` | Concluído |
| `#30` | `1.4.2.1` | Estágio de `lint` (análise estática com `flake8`/`black`) e proteção de variáveis | `@DaviJ` | Concluído |
| `#31` | `1.4.2.2` | Estágio de `test` (`pytest`) com *mocks/fixtures* e teste de regressão socrática | `@DaviJ` | Concluído |

### Frente 3: Rastreabilidade, Documentação e Gestão Ágil
| Issue | Pacote EAP | Entrega | Responsável | Status |
| :--- | :--- | :--- | :--- | :--- |
| `#32` | `1.4.4.1` | Criação de `docs/ARQUITETURA.md` (diagrama Mermaid) e `docs/GUIA_USUARIO.md` | `@Sam` | Concluído |
| `#33` | `1.4.4.2` | Registro da Sprint Review (`docs/SPRINT_REVIEW_M3.md`) e atualização de decisões | `@joao` | Concluído |
| `#23`–`#28` | `1.4.6` | Monitoramento contínuo e atualização dos riscos (`T01`, `T02`, `T03`, `P01`, `P02`) | Todos | Monitorado |

---

## 3. Métricas de Esforço e Distribuição da Equipe

Pra garantir um ritmo sustentável e equilibrar a carga de trabalho, a divisão das tarefas considerou não apenas a contagem de *commits*, mas a **complexidade técnica**, a **especialidade de cada papel** e a **revisão cruzada de Merge Requests (Peer Review)**. Além disso issues do módulo 4 também foram feitas e adiantadas:

| Integrante | Papel Principal | Issues Entregues | Esforço Estimado | Esforço Realizado | Revisões (MRs) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **João Vitor Marques** (`@joao`) | Scrum Master & Dev FrontEnd | `#7`, `#12`, `#13`, `#24`, `#33` | 8h | 7h 30min | MRs de FrontEnd/Docs |
| **Davi José Miranda** (`@DaviJ`) | Dev Backend & QA | `#8`, `#11`, `#23`, `#28`, `#29`, `#30`, `#31` |12h 15min | 10h 15min | MRs de BackEnd/CI-CD |
| **Samuel Brum** (`@Sam`) | Product Owner & Dev Backend | `#9`, `#10`, `#25`, `#27`, `#32` | 7h | 11h | MRs de BackEnd/Prompt/Docs |
| **Total da Sprint** | — | **11 Issues Técnicas/Docs + 6 Riscos** | **27h 15min** | **28h 45min** | **100% revisados** |

### Justificativa da Distribuição e Colaboração do Módulo 3
- **Backend e Automação CI/CD (`@DaviJ`):** Concentrou maior carga horária estimada (`12h 15min`, realizados `10h 15min`) devido à alta complexidade técnica de configurar o pipeline `.gitlab-ci.yml`, isolar chamadas externas à API do Gemini via *mocks/fixtures*, estruturar os testes automatizados de regressão do prompt e implementar a persistência de sessão (`#8`).
- **Interface e Gestão Ágil (`@joao`):** Assumiu `8h` estimadas (`7h 30min` realizados) focadas na experiência do usuário em Streamlit (`#7`), adiantamento de melhorias visuais (`#12`, `#13`), condução do GitLab Board, controle de dependências bloqueantes entre issues e consolidação da revisão da Sprint (`#33`).
- **Engenharia de Prompt e Arquitetura (`@Sam`):** Assumiu `7h` estimadas (`11h` realizados devido ao aprofundamento na integração e documentação) na montagem do payload de contexto (`#9`), definição do comportamento pedagógico de Sintaxe/Lógica (`#10`) e documentação arquitetural/guia de uso (`#32`), atuando também na validação dos critérios de aceite dos Merge Requests como Product Owner.

---

## 4. Acompanhamento de Riscos e Decisões Arquiteturais

Durante a execução do Módulo 3, os riscos mapeados foram tratados diretamente por meio das entregas técnicas:

* **`#23` [Risco T01] Rate Limit e Custos da API Gemini:** Mitigado no pipeline de CI/CD (`#31`) pelo uso obrigatório de *mocks* e *fixtures*, impedindo chamadas reais pagas a cada *push* ou *Merge Request*.
* **`#24` [Risco T02] Latência e Timeout na Resposta:** Tratado na camada de integração (`#9`) e interface (`#7`) com feedback visual de carregamento e captura amigável de exceções.
* **`#25` [Risco T03] Vazamento de Chaves de API:** Mitigado pela exclusão do `.env` no `.gitignore` e configuração das chaves como variáveis *Masked* e *Protected* no GitLab CI/CD (`#30`).
* **`#27` [Risco P01] Bot entregar código pronto sob pressão:** Validado formalmente por meio de caso de teste de regressão em `tests/test_prompts.py` (`#31`), verificando a recusa socrática diante de pedidos de solução completa.
* **`#28` [Risco P02] Alucinação do Modelo de Linguagem:** Mitigado pelo recorte de escopo inicial no módulo de Sintaxe e Lógica Básica (`#10`) com regras restritivas no *System Prompt*.

> **Rastreabilidade:** Todas as decisões arquiteturais e alterações relevantes de escopo desta Sprint encontram-se registradas no arquivo `CHANGELOG.md` e detalhadas em `docs/ARQUITETURA.md` e `docs/RISCOS_E_COMUNICACAO.md`.

---

## 5. Retrospectiva da Sprint

### O que funcionou bem
* A proteção da branch `master` combinada à revisão obrigatória por pares evitou quebras de código e manteve o pipeline verde antes das integrações.
* O mapeamento explícito de dependências (*is blocked by*) no GitLab organizou a ordem de execução entre o desenvolvimento do prompt/payload (`#9`, `#10`) e os testes automatizados (`#31`).

### Pontos de melhoria
* Iniciar a configuração do `.gitlab-ci.yml` e dos testes de regressão ainda mais cedo na Sprint para reduzir o acúmulo de validações nos dias finais.

### Próximos Passos (Módulo 4)
1. **Módulos Avançados de Didática (`#14` — `1.2.3` e `1.2.4`):** Expandir o core pedagógico para os módulos de **Estruturas de Dados e Árvores** e **Processamento de Matrizes** (`4h`).
2. **Filtros de Segurança e Validação (`#15` — `1.2.5` e `1.2.6`):** Implementar camadas adicionais de filtros *Anti-Prompt Injection* e validação do nível de ajuda socrática (`3h`).
3. **Exceções, Retry e Rate Limit (`#16` — `1.3.3` e `1.3.4`):** Implementar tratamento robusto de exceções HTTP/timeout e política de *backoff/retry* para limites de requisições da API Gemini (`4h`).
4. **Parser e Otimização da Resposta (`#17` — `1.3.5` e `1.3.6`):** Refinar a formatação de saída (blocos de código e fórmulas) e habilitar o *streaming* de respostas para reduzir a latência percebida (`3h`).
5. **Ambiente de Homologação (`#18` — `1.4.3`):** Configurar e publicar o ambiente de deploy contínuo da aplicação (`2h`).
6. **Apresentação e Review Final (`#19` — `1.4.5`):** Consolidar a entrega final do projeto, revisar o repositório e preparar a apresentação para a banca/professor (`3h`).
7. **Monitoramento de Risco de Escopo (`#26` — `[Risco E01]`):** Acompanhar ativamente o risco de **Sobrecarga e Atraso nas Entregas** durante a reta final de conclusão do projeto.