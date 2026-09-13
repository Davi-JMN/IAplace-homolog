Estrutura Analítica do Projeto
1.0 Professor Agente (laplace)

    1.1 Gestão e Governança
        1.1.1 Alinhamento do Project Charter e fronteiras de escopo
        1.1.2 Especificação de Requisitos Funcionais/Não-Funcionais
        1.1.3 Configuração de boards, labels e issues no GitLab

    1.2 Core Lógico & Prompt
        1.2.1 Taxonomia de complexidade (nível básico sintático vs. avançado estrutural)
        1.2.2 Formulação de diretrizes de restrição pedagógica 

    1.3 Integração com LLM
        1.3.1 Camada de cliente Gemini e autenticação segura via variáveis de ambiente
        1.3.2 Gerenciamento de contexto/histórico de sessão por usuário/chat

    1.4 Interação com usuário
        1.4.1 Provisionamento do bot e configuração de polling/webhook
        1.4.2 Camada de formatação estrita
        1.4.3 Tratamento de falhas de conexão e retransmissão de eventos
    
    1.5 Infraestrutura, CI/CD e Validação
        1.5.1 Pipeline de CI/CD no GitLab (lint/build/test)
        1.5.2 Suite de testes de prompt injection e aderência socrática
        1.5.3 Extração de logs de sessão e aceite final do MVP