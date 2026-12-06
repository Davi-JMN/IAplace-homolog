# Estrutura Analítica do Projeto (EAP) - IAplace

## 1. Visão Geral (Regra dos 100%)
Abaixo está a decomposição hierárquica do escopo total e tabela da estrutura analítica do projeto *IAplace*. Esta estrutura foi definida para garantir que tenhamos um trabalho bem dividido em pacotes de trabalho (pequenas partes), distribuindo as atividades técnicas, pedagógicas e de infraestrutura ao longo das semanas de desenvolvimento para a equipe de três integrantes.

---

## 2. Estrutura Analítica do Projeto (Tabela)

| Código | Pacote de Trabalho |
|--------|---------------------|
| **1.0** | **IAplace (MVP)** |
| 1.1 | Interface Web (Frontend) |
| 1.1.1 | Configuração Base e Tema Visual |
| 1.1.2 | Área de Chat e Input do Usuário |
| 1.1.3 | Gerenciamento de Session State |
| 1.1.4 | Feedback Visual de Processamento |
| 1.1.5 | Painel Lateral de Configurações |
| 1.2 | Core Pedagógico & Prompt |
| 1.2.1 | System Prompt Base |
| 1.2.2 | Módulo: Sintaxe e Lógica Básica |
| 1.2.3 | Módulo: Estruturas de Dados e Árvores |
| 1.2.4 | Módulo: Processamento de Matrizes |
| 1.2.5 | Filtros Anti-Prompt Injection |
| 1.2.6 | Validador de Nível de Ajuda |
| 1.2.7 | Casos de Teste do Prompt |
| 1.3 | Integração LLM (API Gemini) |
| 1.3.1 | Client HTTP e Variáveis de Ambiente |
| 1.3.2 | Montagem do Payload de Contexto |
| 1.3.3 | Tratamento de Exceções e Timeout |
| 1.3.4 | Lógica de Retry e Rate Limit |
| 1.3.5 | Parser de Saída |
| 1.3.6 | Otimização de Resposta |
| 1.3.7 | Estruturação do Motor de Diálogo e Testes |
| 1.4 | Gestão, Testes e Infraestrutura |
| 1.4.1 | Repositório e Proteção de Branches |
| 1.4.2 | Pipeline CI/CD e Testes Básicos |
| 1.4.2.1 | Estágio de Linting no CI/CD |
| 1.4.2.2 | Testes Automatizados e Mocks no CI/CD |
| 1.4.3 | Ambiente de Homologação (Deploy) |
| 1.4.4 | Documentação de Requisitos e EAP |
| 1.4.4.1 | Documentação de Arquitetura e Guia do Usuário |
| 1.4.4.2 | Documentação de Sprint Review |
| 1.4.5 | Apresentação e Review Final |
| 1.4.5.1 | Release Final (v1.0.0) e README Vitrine |
| 1.4.5.2 | Retrospectiva Pós-Morte e Relatório Final de Gestão |
| 1.4.6 | Matriz de Riscos e Controle de Mudanças |

---

## 3. Decomposição Hierárquica e Pacotes de Trabalho

### 1.0 IAplace (Agente Educacional Socrático)

*1.1 Interface com o Usuário (Frontend Web em Streamlit)*
-   *1.1.1 Configuração Base e Tema Visual:* Setup inicial do Streamlit, definição de cores, tipografia e layout responsivo.
-   *1.1.2 Área de Chat e Input do Usuário:* Implementação dos componentes de renderização de mensagens (st.chat_message) e barra de digitação (st.chat_input).
-   *1.1.3 Gerenciamento de Session State:* Lógica para salvar e recuperar o histórico da conversa atual em memória, garantindo contexto fluido.
-   *1.1.4 Feedback Visual de Processamento:* Inclusão de indicadores de carregamento (spinners) enquanto a aplicação aguarda a resposta da API.
-   *1.1.5 Painel Lateral de Configurações (Sidebar):* Menu lateral para o usuário limpar o histórico do chat ou selecionar o tópico de estudo.

*1.2 Core Pedagógico & Prompt (Engenharia de Prompt)*
-   *1.2.1 System Prompt Base (Persona Socrática):* Criação das regras fundamentais que proíbem o fornecimento de respostas prontas.
-   *1.2.2 Módulo: Sintaxe e Lógica Básica:* Regras de prompt específicas para auxiliar alunos em dúvidas iniciais de sintaxe em linguagens como Java e Python.
-   *1.2.3 Módulo: Estruturas de Dados e Árvores:* Instruções de prompt focadas em criar analogias para explicar listas encadeadas, ponteiros e árvores binárias.
-   *1.2.4 Módulo: Processamento de Matrizes:* Ajustes no prompt para ajudar estudantes com laços de repetição aninhados, acesso a índices e operações complexas com matrizes.
-   *1.2.5 Filtros Anti-Prompt Injection:* Implementação de camadas de segurança no prompt para evitar que o aluno ordene a IA a ignorar as regras socráticas.
-   *1.2.6 Validador de Nível de Ajuda:* Rotina de pós-processamento (ou revisão via prompt) para certificar que a resposta gerada conteve uma pergunta de engajamento ao final.
-   *1.2.7 Casos de Teste do Prompt:* Realização e documentação de testes do System Prompt com problemas reais (níveis básico, intermediário e grafos) e testes adversariais (Jailbreak).

*1.3 Integração LLM (API Gemini)*
-   *1.3.1 Client HTTP e Variáveis de Ambiente:* Isolamento seguro da chave da API no .env e inicialização do client oficial do Google.
-   *1.3.2 Montagem do Payload de Contexto:* Função responsável por formatar o histórico do Streamlit no formato exigido pela API do Gemini.
-   *1.3.3 Tratamento de Exceções e Timeout:* Captura de erros de rede (HTTP 500, Timeout) e exibição de alertas amigáveis para o usuário.
-   *1.3.4 Lógica de Retry e Rate Limit:* Implementação de backoff caso o limite gratuito de requisições por minuto (RPM) da API seja atingido.
-   *1.3.5 Parser de Saída:* Filtro para garantir que a resposta retorne formatada corretamente para o frontend (blocos de código, negritos matemáticos).
-   *1.3.6 Otimização de Resposta:* Implementação da exibição em fluxo da API do Gemini no Streamlit, garantindo que o usuário comece a ler a resposta quase imediatamente, mitigando a percepção de demora e cumprindo a janela de resposta exigida.
-   *1.3.7 Estruturação do Motor de Diálogo e Testes:* Refatoração arquitetural para separar a API, System Prompt e serviço (`src/bot/engine.py` e `src/prompts/system_prompt.py`), além de implementação de testes de diálogo em `src/tests/test_dialogo.py` e configuração de ambiente reprodutível.

*1.4 Gestão, Testes e Infraestrutura*
-   *1.4.1 Repositório e Proteção de Branches:* Setup no GitLab, bloqueio de commits diretos na main e exigência de Merge Requests.
-   *1.4.2 Pipeline CI/CD e Testes Básicos:* Configuração de um script simples no GitLab CI para garantir a execução de testes unitários essenciais exigidos pela disciplina, validando o funcionamento básico do código a cada atualização.
  -   *1.4.2.1 Estágio de Linting no CI/CD:* Configuração do estágio `lint` no `.gitlab-ci.yml` para verificação estática de código e boas práticas em Python (`flake8`/`black`), mantendo as chaves de API protegidas nas variáveis de ambiente do GitLab.
  -   *1.4.2.2 Testes Automatizados e Mocks no CI/CD:* Configuração do estágio `test` no `.gitlab-ci.yml` com `pytest` para execução de testes unitários, de integração e de regressão do prompt utilizando mocks/fixtures para isolar chamadas reais à API da LLM.
-   *1.4.3 Ambiente de Homologação (Deploy):* Configuração de deploy contínuo em plataformas gratuitas (ex: Streamlit Community Cloud ou Render).
-   *1.4.4 Documentação de Requisitos e EAP:* Criação do Project Charter, EAP e manuais de execução no repositório.
  -   *1.4.4.1 Documentação de Arquitetura e Guia do Usuário:* Elaboração de `docs/ARQUITETURA.md` (contendo diagrama de blocos e fluxo de dados em Mermaid) e `docs/GUIA_USUARIO.md` com instruções de uso e interação socrática.
  -   *1.4.4.2 Documentação de Sprint Review:* Criação de `docs/SPRINT_REVIEW_M3.md` com o registro das entregas do Módulo 3, métricas de esforço da equipe e rastreabilidade das mudanças relevantes.
-   *1.4.5 Apresentação e Review Final:* Fechamento formal da Milestone 4, limpeza do backlog (sem issues órfãs), elaboração dos slides em `docs/slides/apresentacao_pitch.pdf` e defesa do trabalho (Pitch de 5 minutos com Live Demo) para a banca/professor.
  -   *1.4.5.1 Release Final (v1.0.0) e README Vitrine:* Atualização do `README.md` para o padrão portfólio (badges de status do pipeline e versão, demonstração visual da interação socrática, guia de instalação testado e tabela de autores), validação do pipeline verde e criação da Git Tag formal `v1.0.0`.
  -   *1.4.5.2 Retrospectiva Pós-Morte e Relatório Final de Gestão:* Criação de `docs/RETROSPECTIVA.md` (análise crítica dos 4 eixos e autoavaliação de maturidade) e `docs/RELATORIO_FINAL_GESTAO.md` (balanço de escopo EAP, métricas de esforço `/estimate` vs. `/spend` e encerramento dos riscos).
-   *1.4.6 Matriz de Riscos e Controle de Mudanças:* Atualização da Matriz de Riscos (técnicos, escopo e pedagógicos) com mitigações e planos de contingência, e criação do `CHANGELOG.md`.