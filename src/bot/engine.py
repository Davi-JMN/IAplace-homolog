import os
from dotenv import load_dotenv

# Importação da biblioteca nova exigida pela Google
from google import genai
from google.genai import types

load_dotenv()

class MotorDialogo:
    def __init__(self, system_prompt: str):
        """
        Inicializa o client HTTP do Gemini e configura a persona socrática.
        """
        chave_api = os.getenv("GEMINI_API_KEY")
        if not chave_api:
            raise ValueError("Erro: GEMINI_API_KEY não encontrada no ficheiro .env")

        # Inicializa a ligação com a SDK atualizada
        self.client = genai.Client(api_key=chave_api)

        config = types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.7
        )

        # Inicia a sessão de chat com o modelo utilizado no seu Spike original
        self.chat = self.client.chats.create(
            model='gemini-3.6-flash',
            config=config
        )

    def enviar_mensagem(self, mensagem_usuario: str) -> str:
        """
        Envia a dúvida do aluno para a IA mantendo o contexto dos turnos anteriores.
        """
        try:
            resposta = self.chat.send_message(mensagem_usuario)
            return resposta.text
        except Exception as e:
            return f"Erro ao processar a resposta da API: {e}"

    def obter_historico(self):
        """
        Retorna o histórico de mensagens para fins de auditoria e testes.
        """
        # A SDK nova utiliza get_history() em vez de um simples atributo history
        return self.chat.get_history()