# 🏛️ Documentação de Arquitetura - IAplace

## Visão Geral
O **IAplace** é um assistente educacional socrático construído com uma arquitetura desacoplada entre a interface de usuário (front-end) e o motor de inteligência artificial (back-end).

## Diagrama de Blocos e Fluxo de Dados (Mermaid)

O diagrama mermaid abaixo ilustra como os dados fluem desde a interação do aluno na interface até a resposta gerada pela API do Google Gemini:
```mermaid
graph TD
    %% Camada de Interface
    subgraph FrontEnd ["Front-End (Streamlit app.py)"]
        A["Aluno digita dúvida / Seleciona tópico"] --> B["Gerenciador de Estado st.session_state"]
        B --> C["Formatador de Payload"]
    end

    %% Camada de Back-End
    subgraph BackEnd ["Back-End (Motor de Diálogo engine.py)"]
        C --> D["MotorDialogo.formatar_payload_historico"]
        D --> E["Gemini Client SDK (google-genai)"]
    end

    %% Camada Externa
    subgraph LLM ["Google Gemini API"]
        E --> F["GenerateContentConfig com System Instruction"]
        F --> G["Geração de Resposta Socrática / Streaming"]
    end

    %% Retorno do Fluxo
    G -->|Stream de Chunks| D
    D -->|Exibição Gradual| B
    B -->|Renderização no Chat| A
```