# Changelog - IAplace

Neste documento registramos as alterações relevantes do projeto, decisões arquiteturais e atualizações técnicas, visando manter a rastreabilidade da evolução do sistema.

## [1.0.1] - Sprint Atual

### 1. Atualização da SDK do Provedor de LLM
* **Mudança:** Migração da biblioteca legada `google.generativeai` para o novo pacote oficial `google.genai`.
* **Motivo:** O terminal acusou aviso de depreciação (*FutureWarning*), indicando que o pacote antigo perdeu o suporte oficial da Google (sem novas atualizações de segurança).
* **Impacto:** O código da classe `MotorDialogo` foi reescrito para suportar a nova sintaxe (`client.chats.create` e `get_history()`), garantindo a longevidade e manutenibilidade.
* **Responsável:** @DaviJ (Davi José Miranda)
* **Vínculo:** Merge Request #11 (Issue #6 completa e fechada)

### 2. Ajuste na Versão do Modelo Base
* **Mudança:** Alteração da configuração do modelo no motor de `gemini-1.5-flash` para `gemini-3.6-flash`.
* **Motivo:** A versão da API retornou código de erro HTTP 404 (*Not Found*) ao instanciar a versão 1.5. A versão 3.6 (homologada no Spike do Módulo 1) demonstrou total compatibilidade.
* **Impacto:** Restabelecimento imediato da conexão e funcionamento adequado do chat, sem alterar a qualidade da condução pedagógica.
* **Responsável:** @DaviJ (Davi José Miranda)
* **Vínculo:** Merge Request #11 (Issue #22 completa e fechada)

### 3. Refatoração da Arquitetura de Instrução (System Prompt)
* **Mudança:** O conteúdo do *System Prompt* foi isolado na constante global `SYSTEM_INSTRUCTION` dentro do ficheiro `src/prompts/system_prompt_base.py`.
* **Motivo:** O acoplamento anterior impedia a importação modular exigida na arquitetura do Módulo 2.
* **Impacto:** O motor agora consome a instrução de forma independente, aplicando o Princípio da Responsabilidade Única (SOLID).
* **Responsável:** @DaviJ (Davi José Miranda)
* **Vínculo:** Merge Request #11 (Issue #22 completa e fechada)