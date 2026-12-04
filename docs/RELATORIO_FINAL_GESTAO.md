# Relatório Final de Gestão — Projeto IAplace

* **Projeto:** IAplace (Agente Educacional Socrático)
* **Disciplina:** Gestão de Projetos de Software (GPS)
* **Repositório:** `cefet-gps-2026 / cemig-02`
* **Data de Fechamento:** Dezembro de 2026

---

## 1. Balanço de Escopo (Planejado vs. Entregue)

O escopo foi planejado na Estrutura Analítica do Projeto (`docs/EAP.md`) seguindo a regra dos 100% e as fronteiras do `docs/PROJECT_CHARTER.md`. Abaixo está o consolidado do que foi **concluído**, **adaptado** durante a execução ou **despriorizado**:

### 1.1. Mapeamento dos Pacotes da EAP

| Código EAP | Pacote de Trabalho | Classificação | Status | Detalhamento da Entrega e Justificativa |
| :--- | :--- | :---: | :---: | :--- |
| **1.1** | **Interface Web (Frontend)** | **Concluído** | Entregue | Interface em Streamlit com temas claro/escuro, `st.session_state`, *spinners* de carregamento (`#12`) e *sidebar* de configurações (`#13`). |
| **1.2** | **Core Pedagógico & Prompt** | **Concluído** | Entregue | `SYSTEM_INSTRUCTION` modularizado, diretrizes por domínio (`#14`), filtros anti-*Prompt Injection* e validador de nível de ajuda (`#15`). |
| **1.3** | **Integração LLM (API Gemini)** | **Adaptado** | Entregue | Fluxo de diálogo e histórico entregues, porém **adaptados** tecnicamente durante o projeto: migração da SDK legada `google.generativeai` para `google.genai`, troca do modelo `gemini-1.5-flash` para `gemini-3.6-flash` e inclusão de tratamento `try/except` para erros `HTTP 503` (MR #11). |
| **1.4** | **Gestão, Testes e Infraestrutura** | **Concluído** | Entregue | Proteção de branch `master`, pipeline CI/CD (`flake8` + `pytest`), matriz de riscos rastreada por issues, `CHANGELOG.md`, retrospectiva e relatório final. |
| **Fora de Escopo** | **App Mobile, Banco Persistente e Juiz de Código** | **Despriorizado** | Não Aplicável | Mantidos fora do escopo conforme fronteiras do *Project Charter* para garantir a entrega do MVP no prazo sem *Scope Creep*. |

---

## 2. Métricas de Esforço (`/estimate` vs. `/spend`)

O rastreamento de tempo foi gerenciado nas *Issues* do GitLab via comandos `/estimate` e `/spend`, organizados nos quatro *Milestones* do semestre.

### 2.1. Consolidado por Módulo (Milestone)

| Milestone / Módulo | Issues Planejadas | Issues Concluídas | Tempo Estimado (`/estimate`) | Tempo Gasto (`/spend`) | Desvio (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Módulo 1:** Iniciação e Planejamento | 3 | 3 | 6h | 6h | 0,0% |
| **Módulo 2:** Gestão e Documentação | 6 | 6 | 16h | 19h | +18,75% |
| **Módulo 3:** Execução Ágil e CI/CD | 15 | 15 | 25h | 26h 45min | +7,0% |
| **Módulo 4:** Conclusão e Apresentação | 11 | 11 | 27h | Xh | X% |
| **Total Geral do Projeto** | **35** | **35** | **74h** | **Xh** | **X%** |

*(Nota: O Módulo 4 contempla 10 issues de entrega técnica/documental e 1 issue de monitoramento contínuo de risco `#26`.)*

### 2.2. Comparativo Visual de Esforço por Módulo

```text
Módulo 1 (Iniciação)    | Est: 6h  [██████]
                        | Real: 6h [██████] (0%)

Módulo 2 (Gestão/Docs)  | Est: 16h [████████████████]
                        | Real: 19h[███████████████████] (+18,75%)

Módulo 3 (Ágil e CI/CD) | Est: 25h [█████████████████████████]
                        | Real: 26h 45min[███████████████████████████] (+7,0%)

Módulo 4 (Conclusão)    | Est: 27h [███████████████████████████]
                        | Real: Xh [___________________________] (X%)
```

### 2.3. Distribuição de Esforço por Integrante

| Integrante | Papel Principal | Horas Estimadas | Horas Registradas (`/spend`) | Principais Frentes Atuantes |
| :--- | :--- | :---: | :---: | :--- |
| **João Vitor Marques (`@joao`)** | Scrum Master & Dev FrontEnd | Xh | Xh | Interface Streamlit (`#4`, `#12`, `#13`), gestão de *Milestones*, MRs, Matriz de Riscos (`#21`) e relatórios finais (`#35`). |
| **Davi José Miranda (`@DaviJ`)** | Dev Backend & QA | Xh | Xh | Integração Gemini API (`#6`, `#22`), migração `google.genai`, tratamento `HTTP 503` e pipeline CI/CD (`#30`, `#31`). |
| **Samuel Brum (`@Sam`)** | Product Owner & Dev Backend | Xh | Xh | Engenharia de *System Prompt* (`#5`), módulos didáticos (`#14`), filtros anti-*jailbreak* (`#15`) e documentação de arquitetura (`#32`). |

### 2.4. Análise de Variação de Esforço
* **Subestimação Pontual no Módulo 2 (+18,75%):** O consumo de `19h` frente às `16h` estimadas decorreu da refatoração arquitetural do `System Prompt` e da necessidade de migrar a biblioteca `google.generativeai` para `google.genai` após erros de compatibilidade (`HTTP 404`).
* **Estabilidade de Execução no Módulo 3 (+7,0%):** Mesmo sendo o marco com maior volume de entregas (15 *issues*), o desvio entre estimado (`25h`) e realizado (`26h 45min`) manteve-se baixo graças à modularização concluída no módulo anterior e à automação de testes no CI/CD.

---

## 3. Encerramento dos Riscos

Todos os riscos levantados na Matriz de Riscos (`docs/RISCOS_E_COMUNICACAO.md`) e rastreados no GitLab com a etiqueta `Risco` foram auditados no encerramento do projeto:

| ID | Risco Mapeado | Dono | P x I | Ocorreu? | Comportamento na Prática e Eficácia da Mitigação | Estado Final |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **T01** | Rate Limit e Custos da API Gemini | `@DaviJ` | Média x Alto | Não | O controle de requisições e os limites orientados na interface evitaram bloqueios de cota (`HTTP 429`). | Encerrado (Não Ocorrido) |
| **T02** | Latência e Timeout na Resposta | `@joao` | Alta x Médio | Parcial | Em consultas mais longas a API levou alguns segundos, mas os *spinners* visuais (`#12`) evitaram cliques duplicados e mantiveram boa usabilidade. | Mitigado e Encerrado |
| **T03** | Vazamento de Chaves de API | `@Sam` | Baixa x Alto | Não | O uso estrito de `.env` (ignorado no Git) e variáveis protegidas no GitLab CI/CD (`#6`) impediu qualquer exposição de credenciais. | Encerrado (Não Ocorrido) |
| **T04** | Indisponibilidade da API (`HTTP 503`) | `@DaviJ` | Alta x Alto | **Sim** | Concretizou-se durante os testes por alta demanda nos servidores da Google. A mitigação (`try/except` no `engine.py`) funcionou, evitando *crash* no Streamlit e exibindo mensagem controlada. | **Ocorrido, Mitigado e Fechado** |
| **E01** | Sobrecarga e Atraso nas Entregas (`#26`) | `@joao` | Média x Alto | Não | O respeito às fronteiras do *Project Charter* e a divisão clara entre frontend, backend e prompt permitiram concluir o escopo dentro do prazo. | Encerrado (Não Ocorrido) |
| **P01** | Quebra da Persona Socrática (*Prompt Injection*) | `@Sam` / `@DaviJ` | Alta x Alto | Parcial | Durante os testes adversariais (`#20`), tentativas de forçar código pronto foram bloqueadas pelo `SYSTEM_INSTRUCTION` e filtros de validação (`#15`). | Mitigado e Encerrado |
| **P02** | Alucinação do Modelo de Linguagem | `@DaviJ` | Média x Médio | Não | A calibração do modelo `gemini-3.6-flash` e a opção de limpeza de contexto na *sidebar* (`#13`) evitaram desvios conceituais graves. | Encerrado (Não Ocorrido) |