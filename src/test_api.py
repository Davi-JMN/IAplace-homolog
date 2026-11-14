import os
from dotenv import load_dotenv
from google import genai


def testar_conexao_gemini():
    # 1. Carrega as variáveis de ambiente do arquivo .env
    load_dotenv()

    # 2. Resgata a chave de forma segura (RNF02)
    chave_api = os.getenv("GEMINI_API_KEY")

    if not chave_api:
        print("Erro: Chave da API não encontrada. Configure o arquivo .env.")
        return

    # 3. Faz a requisição de teste
    try:
        print("Conectando à API do Gemini...\n")

        client = genai.Client(api_key=chave_api)

        prompt = (
            "Atue como um professor socrático de programação. Um aluno perguntou: "
            "'Como faço para iterar sobre uma lista em Python?'. "
            "Dê uma resposta curta de no máximo 2 linhas, guiando o raciocínio dele, "
            "mas SEM entregar o código pronto."
        )

        # Atualização: Usando a API de Chat e o modelo gemini-3.6-flash
        chat = client.chats.create(model="gemini-3.6-flash")
        resposta = chat.send_message(prompt)

        print("--- Resposta do Professor Agente ---")
        print(resposta.text.strip())
        print("------------------------------------")

    except Exception as e:
        print(f"Ocorreu um erro na requisição: {e}")


if __name__ == "__main__":
    testar_conexao_gemini()
