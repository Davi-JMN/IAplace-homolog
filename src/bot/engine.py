import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.prompts.system_prompt_base import SYSTEM_INSTRUCTION

load_dotenv()


class MotorDialogo:
    def __init__(
        self,
        system_prompt: str = SYSTEM_INSTRUCTION,
        model_name: str = "gemini-3.6-flash",
        temperature: float = 0.2,
        max_retries: int = 2,
        backoff_base: float = 1.5,
    ):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("A variável de ambiente GEMINI_API_KEY não foi encontrada.")

        self.system_prompt = system_prompt
        self.model_name = model_name
        self.temperature = temperature
        self.max_retries = max_retries
        self.backoff_base = backoff_base
        self.total_tokens_sessao = 0

        self.client = genai.Client(api_key=api_key)
        self.chat = self._criar_sessao_chat()

    def _criar_sessao_chat(self, history=None, history=None):
        try:
            config = types.GenerateContentConfig(
                system_instruction=self.system_prompt,
                temperature=self.temperature,
                max_output_tokens=300,
                thinking_config=types.ThinkingConfig(thinking_budget=0),
            )
        except Exception:
            config = types.GenerateContentConfig(
                system_instruction=self.system_prompt,
                temperature=self.temperature,
                max_output_tokens=300,
            )

        return self.client.chats.create(
            model=self.model_name,
            config=config,
            history=history if history else []
        )
        return self.client.chats.create(model=self.model_name, config=config, history=history if history else [])

    def limpar_contexto(self, historico_previo=None, historico_previo=None) -> None:
        """Reinicia o histórico da conversa e zera o contador de tokens da sessão."""
        self.chat = self._criar_sessao_chat(history=historico_previohistory=historico_previo)
        self.total_tokens_sessao = 0

    def obter_historico(self):
        """Retorna o histórico atual da sessão de chat."""
        return self.chat.get_history()

    def _extrair_tokens(self, resposta) -> int:
        metadata = getattr(resposta, "usage_metadata", None)
        if metadata:
            return getattr(metadata, "total_token_count", 0) or 0
        return 0

    def _detectar_looping(self, texto: str) -> bool:
        """Verifica se a resposta está vazia ou presa em repetição excessiva de linhas."""
        if not texto or not texto.strip():
            return True

        linhas = [linha.strip() for linha in texto.splitlines() if linha.strip()]
        if len(linhas) >= 6:
            linhas_unicas = set(linhas)
            if len(linhas_unicas) / len(linhas) < 0.4:
                return True

        return False

    def _eh_erro_rate_limit(self, erro: Exception) -> bool:
        codigo = getattr(erro, "code", None)
        mensagem = str(erro).upper()
        return codigo == 429 or "429" in mensagem or "RESOURCE_EXHAUSTED" in mensagem

    def _eh_erro_indisponibilidade(self, erro: Exception) -> bool:
        codigo = getattr(erro, "code", None)
        mensagem = str(erro).upper()
        return codigo == 503 or "503" in mensagem or "UNAVAILABLE" in mensagem

    def enviar_mensagem(self, mensagem: str) -> dict:
        if not mensagem or not mensagem.strip():
            return {
                "texto": "Por favor, digite uma dúvida ou trecho de código para começarmos.",
                "tokens": 0,
            }

        for tentativa in range(self.max_retries + 1):
            try:
                resposta = self.chat.send_message(mensagem)
                texto_resposta = getattr(resposta, "text", "") or ""
                tokens_gastos = self._extrair_tokens(resposta)
                self.total_tokens_sessao += tokens_gastos

                if self._detectar_looping(texto_resposta):
                    self.limpar_contexto()
                    return {
                        "texto": (
                            "⚠️ Notei uma instabilidade na geração da resposta e reiniciei o contexto "
                            "da conversa para evitar informações imprecisas. Por favor, reformule sua dúvida."
                        ),
                        "tokens": tokens_gastos,
                    }

                return {
                    "texto": texto_resposta,
                    "tokens": tokens_gastos,
                }

            except Exception as erro:
                eh_429 = self._eh_erro_rate_limit(erro)
                eh_503 = self._eh_erro_indisponibilidade(erro)

                if (eh_429 or eh_503) and tentativa < self.max_retries:
                    tempo_espera = self.backoff_base * (2**tentativa)
                    print(
                        f"[MotorDialogo] Tentativa {tentativa + 1} falhou ({erro}). " f"Retentando em {tempo_espera:.1f}s..."
                    )
                    time.sleep(tempo_espera)
                    continue

                if eh_429:
                    return {
                        "texto": "⚠️ Estamos processando muitos estudos no momento, tente mais tarde de novo.",
                        "tokens": 0,
                    }

                if eh_503:
                    return {
                        "texto": (
                            "⚠️ O servidor do assistente está temporariamente indisponível por alta demanda. "
                            "Aguarde alguns instantes e tente novamente."
                        ),
                        "tokens": 0,
                    }

                return {
                    "texto": f"⚠️ Não foi possível processar sua solicitação no momento. Detalhe técnico: {erro}",
                    "tokens": 0,
                }

        return {
            "texto": "⚠️ Estamos processando muitos estudos no momento, tente mais tarde de novo.",
            "tokens": 0,
        }

    def enviar_mensagem_stream(self, mensagem: str, resultado_meta: dict | None = None):
        """Envia a mensagem em fluxo (streaming) para reduzir o tempo de espera na tela."""
        if resultado_meta is None:
            resultado_meta = {}
        resultado_meta["tokens"] = 0

        if not mensagem or not mensagem.strip():
            yield "Por favor, digite uma dúvida ou trecho de código para começarmos."
            return

        for tentativa in range(self.max_retries + 1):
            inicio = time.perf_counter()
            tokens_gastos = 0
            iniciou_envio = False

            try:
                for chunk in self.chat.send_message_stream(mensagem):
                    tokens_chunk = self._extrair_tokens(chunk)
                    if tokens_chunk > 0:
                        tokens_gastos = tokens_chunk

                    texto_chunk = getattr(chunk, "text", "") or ""
                    if texto_chunk:
                        iniciou_envio = True
                        yield texto_chunk

                self.total_tokens_sessao += tokens_gastos
                resultado_meta["tokens"] = tokens_gastos
                duracao = time.perf_counter() - inicio
                print(f"[MotorDialogo] Resposta concluída em {duracao:.2f}s ({tokens_gastos} tokens).")

                if not iniciou_envio:
                    yield "⚠️ Não recebi uma resposta válida do assistente. Tente reformular sua dúvida."
                return

            except Exception as erro:
                eh_429 = self._eh_erro_rate_limit(erro)
                eh_503 = self._eh_erro_indisponibilidade(erro)

                if not iniciou_envio and (eh_429 or eh_503) and tentativa < self.max_retries:
                    tempo_espera = self.backoff_base * (2**tentativa)
                    print(
                        f"[MotorDialogo] Tentativa {tentativa + 1} falhou ({erro}). " f"Retentando em {tempo_espera:.1f}s..."
                    )
                    time.sleep(tempo_espera)
                    continue

                if iniciou_envio:
                    self.total_tokens_sessao += tokens_gastos
                    resultado_meta["tokens"] = tokens_gastos
                    yield f"\n\n⚠️ A conexão foi interrompida durante a resposta: {erro}"
                    return

                if eh_429:
                    yield "⚠️ Estamos processando muitos estudos no momento, tente mais tarde de novo."
                    return

                if eh_503:
                    yield (
                        "⚠️ O servidor do assistente está temporariamente indisponível por alta demanda. "
                        "Aguarde alguns instantes e tente novamente."
                    )
                    return

                yield f"⚠️ Não foi possível processar sua solicitação no momento. Detalhe técnico: {erro}"
                return

        yield "⚠️ Estamos processando muitos estudos no momento, tente mais tarde de novo."

    @staticmethod
    def formatar_payload_historico(mensagens_streamlit):
        """
        Issue 1.3.2: Pega o histórico armazenado pelo Streamlit e o formata
        no padrão de payload exigido pela API do Gemini.
        """
        payload_gemini = []
        for msg in mensagens_streamlit:
            # Ignora a mensagem inicial de boas-vindas do assistente para não poluir o contexto da LLM
            if msg["role"] == "assistant" and "Olá! Sou o IAplace" in msg["content"]:
                continue

            papel = "user" if msg["role"] == "user" else "model"
            payload_gemini.append(types.Content(role=papel, parts=[types.Part.from_text(text=msg["content"])]))
        print(f"[DEBUG Payload] Total de mensagens empacotadas para o Gemini: {len(payload_gemini)}")
        return payload_gemini

    @staticmethod
    def formatar_payload_historico(mensagens_streamlit):
        """
        Issue 1.3.2: Pega o histórico armazenado pelo Streamlit e o formata
        no padrão de payload exigido pela API do Gemini.
        """
        payload_gemini = []
        for msg in mensagens_streamlit:
            # Ignora a mensagem inicial de boas-vindas do assistente para não poluir o contexto da LLM
            if msg["role"] == "assistant" and "Olá! Sou o IAplace" in msg["content"]:
                continue
                
            papel = "user" if msg["role"] == "user" else "model"
            payload_gemini.append(
                types.Content(
                    role=papel,
                    parts=[types.Part.from_text(text=msg["content"])]
                )
            )
        print(f"[DEBUG Payload] Total de mensagens empacotadas para o Gemini: {len(payload_gemini)}")
        return payload_gemini