# Termo de Abertura do Projeto (Project Charter) - IAplace

## 1. Justificativa do Projeto
No ambiente acadêmico, os estudantes frequentemente enfrentam dificuldades para alcançar uma compreensão profunda das disciplinas de programação. Os livros quase não são mais usados, ferramentas de busca tradicionais (como google e Stack Overflow) e assistentes genéricos tendem a entregar respostas prontas, o que resolve o problema de forma rápida, mas prejudica na formação do conhecimento. 
O nosso projeto **IAplace** surge para preencher esse espaço: um agente focado em explicar o "porquê" e o funcionamento "por trás dos panos". A construção desse agente na disciplina de Gestão de Projetos de Software (GPS) tem a intenção de entregar uma ferramenta que atue como um tutor paciente, reduzindo a carga de atendimento dos professores e garantindo que o aluno realmente aprenda o conteúdo.

## 2. Requisitos de Alto Nível e Proposta de Valor
Nossa postura é que o aluno obtenha conhecimento com o diálogo e questionamento sucessivos. O IAplace não é um pai que vai entregar soluções prontas ou blocos de código completos.
*   **O que o sistema fará:** O agente guiará a construção do conhecimento, fazendo perguntas e questionamentos, fornecendo analogias didáticas e mantendo o contexto da sessão atual de estudo do aluno.
*   **Foco Inicial:** Auxiliar no entendimento desde a matéria mais simples até conceitos avançados na área da tecnologia, sempre instigando o raciocínio crítico e a autonomia.

## 3. Premissas e Restrições
*   **Stack Tecnológica:** A nossa equipe utilizará Python e Streamlit para o frontend web, com integração via API ao modelo LLM Gemini.
*   **Gestão e Versionamento:** Todo o gerenciamento de issues, documentação e versionamento de código será centralizado no GitLab.
*   **Integração Contínua (CI/CD):** É obrigatório o uso de pipeline CI/CD no repositório para garantir as entregas constantes.
*   **Restrição Pedagógica:** Proibição de prompts que escrevam a resposta final completa como um código inteiro ou por extenso explicada.

## 4. Objetivos SMART
*   **S (Específico):** Desenvolver um assistente web utilizando Python, Streamlit e API do Gemini, configurado via engenharia de prompt para guiar o aprendizado sem dar a resposta pronta.
*   **M (Mensurável):** O sistema deve sustentar conversas contínuas onde a taxa de entrega de respostas diretas seja zero, ou quase, com o diálogo socrático (perguntas e respostas entre o aluno e o agente) validado através dos logs de interação.
*   **A (Atingível):** O projeto é tecnicamente viável e possível de ser executado pela equipe de três integrantes utilizando o modo gratuito das tecnologias escolhidas.
*   **R (Relevante):** Resolve o aprendizado superficial dos alunos e reduz a sobrecarga de dúvidas repetitivas, assim ajudando diretamente o ambiente acadêmico.
*   **T (Temporal):** O Produto Mínimo Viável (MVP) funcional deve ser entregue, com repositório e CI/CD configurados, até o final das 15 semanas do nosso semestre letivo.

## 5. Fronteiras do Escopo 

**O que ESTÁ DENTRO do escopo (Compromisso da equipe):**
* Interface web responsiva desenvolvida em Python com Streamlit.
* Integração com a API do Google Gemini.
* Engenharia de Prompt detalhada para garantir que o aluno não burle o agente atrás da resposta.
* Suporte para conversas em chat com retenção do contexto da sessão atual.

**O que ESTÁ FORA do escopo (Anti-Scope Creep):**
*   Não faremos um aplicativo mobile nativo (iOS/Android).
*   Não criaremos um modelo de LLM próprio ou treinado do zero.
*   Não haverá sistema de login com banco de dados persistente para salvar o histórico de longo prazo (nosso foco é no funcionamento da sessão).
*   Não implementaremos funcionalidades de juiz, como corretor de código para alunos.

## 6. Critérios de Sucesso e Riscos Iniciais
*   **Critérios de Sucesso:** Entrega da aplicação em ambiente web acessível e validação de que o bot conduz o aluno à resposta de forma socrática, comprovada via logs ou demonstração prática.
*   **Riscos Iniciais:** 
    *   *Prompt Injection:* Usuários contornarem as regras socráticas. (Vamos tentar mitigar com testes exaustivos de prompt).
    *   *Exposição de Segredos:* Vazamento da chave da API. (Vamos mitigar com o uso correto das variáveis do GitLab CI/CD).