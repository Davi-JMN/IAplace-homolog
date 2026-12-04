# Retrospectiva Pós-Morte — Projeto IAplace

* **Projeto:** IAplace (Assistente Educacional Socrático)
* **Repositório:** `cefet-gps-2026 / cemig-02` (GitLab)
* **Período Avaliado:** Semestre 2026.2 (Módulos 1 a 4)
* **Equipe:** João Vitor Marques (`@joao`), Davi José Miranda (`@DaviJ`) e Samuel Brum (`@Sam`)

---

## 1. O que Funcionou Muito Bem? (Acertos)

### Visão Geral da Equipe
* **Governança e Uso Disciplinado do GitLab:** A proteção da branch `master`, o uso de *Merge Requests* com revisão cruzada e a organização das 35 *issues* em 4 *Milestones* mantiveram total visibilidade do andamento do projeto.
* **Automação de Qualidade (CI/CD):** A configuração da pipeline com `flake8` e `pytest` (`#30` e `#31`) garantiu padronização de código e validação automática a cada integração.
* **Arquitetura Modular:** A separação entre interface (`Streamlit`), motor de diálogo (`src/bot/engine.py`) e diretrizes pedagógicas (`src/prompts/system_prompt_base.py`) facilitou o desenvolvimento paralelo sem conflitos graves de código.
* **Fidelidade à Proposta Socrática:** O agente manteve a postura pedagógica de guiar o aluno por meio de questionamentos, resistindo às baterias de testes adversariais (`#20`).

### Perspectiva Scrum Master & FrontEnd (`@joao`)
* **Rastreabilidade de Gestão:** A decomposição da EAP em pacotes menores e o vínculo direto entre *Issues*, *Merge Requests* e `CHANGELOG.md` facilitaram o controle de progresso e a auditoria de riscos.
* **Interface Reativa no Streamlit:** A implementação do `st.session_state`, temas claro/escuro (`#4`), indicadores visuais de processamento (`#12`) e painel lateral (`#13`) entregou uma experiência fluida ao usuário.

---

## 2. O que Deu Errado ou Gerou Atrito? (Erros e Gargalos)

### Visão Geral da Equipe
* **Subestimação de Horas em Tarefas de Integração (Módulos 2 e 3):** A necessidade de migrar a biblioteca legada `google.generativeai` para `google.genai` e trocar o modelo para `gemini-3.6-flash` (MR #11) gerou retrabalho não previsto, elevando o tempo gasto do Módulo 2 de `16h` para `19h` (+18,75%).
* **Instabilidade Externa da API (`HTTP 503`):** Picos de demanda nos servidores da Google derrubaram a aplicação durante os testes iniciais antes da inclusão de tratamento de exceções (`try/except`) no `engine.py`.
* **Acoplamento Inicial do System Prompt:** No início do desenvolvimento, as instruções socráticas estavam acopladas a funções locais de teste, exigindo refatoração para permitir importação modular entre frontend e backend.
* **Concentração do Registro de Esforço na Reta Final do Módulo 4:** Embora os Módulos 1 a 3 tenham tido apontamento rigoroso de `/spend`, na reta final do Módulo 4 a equipe priorizou o fechamento técnico das entregas e deixou a consolidação final das horas gastas para o encerramento do marco.

### Perspectiva Scrum Master & FrontEnd (`@joao`)
* **Ajustes Reativos de Interface:** Mudanças na estrutura de retorno do motor de diálogo exigiram adaptações rápidas na camada de renderização do Streamlit para manter a estabilidade da sessão.
* **Equilíbrio entre Gestão e Código na Reta Final:** Conciliar a finalização das entregas visuais (`#12`, `#13`) com a atualização simultânea de toda a documentação de gestão e apontamentos de tempo exigiu esforço extra no fechamento do Módulo 4.

---

## 3. O que Faríamos Diferente se Começássemos Hoje?

1. **Spike Técnico Completo de SDK e Modelos no Módulo 1:** Validar não apenas a conexão inicial, mas a estabilidade e o ciclo de vida da SDK oficial (`google.genai`) antes de iniciar a codificação do motor.
2. **Definition of Done (DoD) com Apontamento Obrigatório:** Exigir que nenhuma *Issue* seja movida para *Closed* sem o registro imediato de `/spend` e a atualização do `CHANGELOG.md` no mesmo *Merge Request*.
3. **Tratamento de Resiliência desde o Primeiro Protótipo:** Implementar blocos `try/except`, *retries* e mensagens de *fallback* para erros de rede (`HTTP 429` e `HTTP 503`) antes de liberar testes de integração.
4. **Testes Adversariais Contínuos:** Integrar casos de teste de *Prompt Injection* diretamente na suíte automatizada do `pytest` desde as primeiras versões do `SYSTEM_INSTRUCTION`.

---

## 4. Autoavaliação de Maturidade da Equipe

### João Vitor Marques (`@joao`) — Scrum Master & Dev FrontEnd
* **Nível de Maturidade:** 4 / 5 (Consolidado)
* **Colaboração, Prazos e Autonomia:** Ao longo do semestre, desenvolvi autonomia para estruturar o fluxo ágil no GitLab (proteção de branches, *Milestones*, gestão proativa de riscos e rastreabilidade documental) e conduzir o frontend em Streamlit. A colaboração com o time funcionou de forma direta na resolução de bloqueios técnicos, e os prazos dos marcos foram respeitados, tendo como principal lição a importância de manter o ritmo contínuo de apontamento de métricas até o último dia de entrega.

### Davi José Miranda (`@DaviJ`) — Dev Backend & Quality Assurance
* **Nível de Maturidade:** *(Aguardando nota individual — ex: 4 / 5)*
* **Colaboração, Prazos e Autonomia:** *(Espaço para o Davi descrever sua evolução na integração com a API Gemini, autonomia na migração da SDK `google.genai`, tratamento de exceções no `engine.py`, criação dos testes automatizados e cumprimento dos prazos do backend).*

### Samuel Brum (`@Sam`) — Product Owner & Dev Backend
* **Nível de Maturidade:** *(Aguardando nota individual — ex: 4 / 5)*
* **Colaboração, Prazos e Autonomia:** *(Espaço para o Samuel descrever sua atuação na definição e proteção do escopo, engenharia do *System Prompt* socrático, colaboração nos testes pedagógicos e entrega dos artefatos no prazo).*