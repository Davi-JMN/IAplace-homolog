# Changelog - IAplace

Neste documento registramos as alterações relevantes do projeto, decisões arquiteturais e atualizações técnicas, visando manter a rastreabilidade da evolução do sistema.

## [1.0.1] - Sprint Atual

### 1. Atualização da SDK do Provedor de LLM
- **Mudança:** Migração da biblioteca legada `google.generativeai` para o novo pacote oficial `google.genai`.
- **Motivo:** O terminal acusou aviso de depreciação (*FutureWarning*), indicando que o pacote antigo perdeu o suporte oficial da Google (sem novas atualizações de segurança).
- **Impacto:** O código da classe `MotorDialogo` foi reescrito para suportar a nova sintaxe (`client.chats.create` e `get_history()`), garantindo a longevidade e manutenibilidade.
- **Responsável:** @DaviJ (Davi José Miranda)
- **Vínculo:** Merge Request #11 (Issue #6 completa e fechada)

### 2. Ajuste na Versão do Modelo Base
- **Mudança:** Alteração da configuração do modelo no motor de `gemini-1.5-flash` para `gemini-3.6-flash`.
- **Motivo:** A versão da API retornou código de erro HTTP 404 (*Not Found*) ao instanciar a versão 1.5. A versão 3.6 (homologada no Spike do Módulo 1) demonstrou total compatibilidade.
- **Impacto:** Restabelecimento imediato da conexão e funcionamento adequado do chat, sem alterar a qualidade da condução pedagógica.
- **Responsável:** @DaviJ (Davi José Miranda)
- **Vínculo:** Merge Request #11 (Issue #22 completa e fechada)

### 3. Refatoração da Arquitetura de Instrução (System Prompt)
- **Mudança:** O conteúdo do *System Prompt* foi isolado na constante global `SYSTEM_INSTRUCTION` dentro do ficheiro `src/prompts/system_prompt_base.py`.
- **Motivo:** O acoplamento anterior impedia a importação modular exigida na arquitetura do Módulo 2.
- **Impacto:** O motor agora consome a instrução de forma independente, aplicando o Princípio da Responsabilidade Única (SOLID).
- **Responsável:** @DaviJ (Davi José Miranda)
- **Vínculo:** Merge Request #11 (Issue #22 completa e fechada)

### 4. Adicionado e Alterado (Escopo e Planejamento do Módulo 3)

- **Mudança:** Decomposição e inclusão dos pacotes de trabalho `1.4.2.1` (Estágio de Linting no CI/CD), `1.4.2.2` (Testes Automatizados e Mocks no CI/CD), `1.4.4.1` (Documentação de Arquitetura e Guia do Usuário) e `1.4.4.2` (Documentação de Sprint Review) na Estrutura Analítica do Projeto (`EAP.md`) e no GitLab Board.
- **Motivo:** Adequação do backlog às entregas obrigatórias das Frentes 1, 2 e 3 do Módulo 3 (Execução Ágil, Sprints e Automação CI/CD), garantindo cobertura formal para análise estática de código, testes de regressão do prompt com isolamento da API (mocks/fixtures) e documentação técnica e ágil.
- **Impacto:** Acréscimo de 11 horas no esforço total estimado da Sprint do Módulo 3 (distribuídas entre FrontEnd/SM, Backend/QA e PO), definição de dependências bloqueantes entre tarefas no board e formalização dos artefatos de arquitetura (`Mermaid`) e revisão da Sprint.
- **Responsável:** João Vitor Marques (`@joao` — Scrum Master)
- **Vínculo:** Issues `#30`, `#31`, `#32`, `#33` e Merge Request de atualização da EAP.

### 5. Adicionado e Alterado (Escopo de Encerramento do Módulo 4)

- **Mudança:** Decomposição do pacote `1.4.5` com a inclusão dos subpacotes `1.4.5.1` (Release Final `v1.0.0` e `README.md` Vitrine) e `1.4.5.2` (Retrospectiva Pós-Morte e Relatório Final de Gestão) na Estrutura Analítica do Projeto (`EAP.md`), além da atualização do escopo de `1.4.5` para contemplar os slides oficiais (`docs/slides/apresentacao_pitch.pdf`) e o encerramento formal da Milestone 4.
- **Motivo:** Adequação do escopo às entregas obrigatórias das Frentes 1, 2, 3 e 4 do Módulo 4 (Conclusão, Demonstração ao Vivo e Retrospectiva), assegurando rastreabilidade formal para o congelamento da release `v1.0.0`, os relatórios de encerramento e a governança do backlog.
- **Impacto:** Acréscimo de 5 horas no esforço estimado do Módulo 4 (`2h` em `1.4.5.1` para `@DaviJ` e `3h` em `1.4.5.2` para `@joao`), formalizando os artefatos finais de portfólio, métricas de esforço e lições aprendidas.
- **Responsável:** João Vitor Marques (`@joao` — Scrum Master)
- **Vínculo:** Issues `1.4.5.1`, `1.4.5.2` e `#19` (Merge Request de atualização da EAP e Changelog).