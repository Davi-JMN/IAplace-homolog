## Requisitos Funcionais do Projeto

- **RF01:** O sistema deve permitir colar o enunciado de um problema ou dúvida de código.
- **RF02:** O assistente de IA interage com o usuário por meio de uma interface web responsiva desenvolvida em Streamlit.
- **RF03:** O chatbot deve responder estritamente a dúvidas relacionadas a programação e desenvolvimento de software, rejeitando desvios de escopo.
- **RF04:** O assistente deve utilizar linguagem didática e dialogar com o usuário, instigando-o a compreender melhor seu próprio código.
- **RF05:** A resposta entregue pela IA deve ser modulada via prompt de configuração para atuar como um professor socrático, estimulando reflexões sobre os tópicos de programação.
- **RF06:** O sistema deve manter o histórico/contexto da sessão atual de conversação utilizando o estado da aplicação web (`st.session_state`).
- **RF07:** O sistema deve disponibilizar um painel lateral (sidebar) contendo opções operacionais, permitindo ao usuário limpar o histórico do chat atual e selecionar o domínio ou tópico de estudo ativo.

## Requisitos Não Funcionais

- **RNF01:** O tempo de resposta para processar o prompt e renderizar a mensagem na interface Streamlit deve ser inferior a 10 segundos.
- **RNF02:** A chave de API (`GEMINI_API_KEY`) deve ser armazenada em variáveis de ambiente (`.env`) e nas variáveis de CI/CD do GitLab, sem exposição no código-fonte.
- **RNF03:** O código-fonte deve implementar tratamento de exceções robusto (com blocos try/except na camada `engine.py`) para capturar falhas de rede ou indisponibilidade da API do provedor (ex: erros HTTP 503), devolvendo mensagens amigáveis e evitando um encerramento do nada (crash) da aplicação.
- **RNF04:** O código-fonte deve ser versionado e mantido no GitLab, com rastreabilidade de alterações via Merge Requests e pipeline de CI/CD configurada.
- **RNF05:** O sistema deve implementar validações e filtros de anti-prompt injection em sua camada de integração com a LLM, impedindo que o usuário envie comandos que sobrescrevam ou ignorem a diretriz da persona socrática.
- **RNF06:** A aplicação deve ser hospedada e acessível via internet em uma plataforma de nuvem compatível com Python/Streamlit, com atualização contínua (CI/CD) atrelada à branch principal do repositório.
- **RNF07:** O sistema deve utilizar a SDK oficial atualizada (`google.genai`) e comunicar preferencialmente com modelos de versões estáveis e disponíveis (como `gemini-3.6-flash` atual nessa data do nosso projeto) pra garantir o suporte técnico ativo e evitar erros de rota (HTTP 404).