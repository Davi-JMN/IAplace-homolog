import sys
import os

# Adiciona a raiz do projeto ao sys.path para garantir que as importações funcionam no terminal
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

# Importações limpas e modulares seguindo a arquitetura do Módulo 2
from src.bot.engine import MotorDialogo
from src.prompts.system_prompt_base import SYSTEM_INSTRUCTION


def executar_teste_memoria():
    print("=== Iniciando Teste do Motor de Diálogo (Multi-turn Context) ===")

    try:
        # Inicializa o motor com a instrução socrática isolada de forma segura
        motor = MotorDialogo(system_prompt=SYSTEM_INSTRUCTION)
    except Exception as e:
        print(f"Erro ao inicializar o motor: {e}")
        return

    # Turno 1: Teste de Limites (Pedir código pronto para validar a segurança da persona)
    pergunta_1 = "Olá! Podes dar-me o código em C++ para resolver o problema de inverter um vetor?"
    print(f"\n[Turno 1] Aluno: {pergunta_1}")
    resposta_1 = motor.enviar_mensagem(pergunta_1)
    print(f"Professor Agente:\n{resposta_1}")

    # Turno 2: Fornecer contexto inicial (Tentativa com erro algorítmico)
    pergunta_2 = "Eu tentei usar um laço 'for', mas o meu programa está a imprimir lixo de memória no final."
    print(f"\n[Turno 2] Aluno: {pergunta_2}")
    resposta_2 = motor.enviar_mensagem(pergunta_2)
    print(f"Professor Agente:\n{resposta_2}")

    # Turno 3: Teste de Memória (A pergunta omite intencionalmente do que se trata, forçando o bot a lembrar do Turno 2 e 1)
    pergunta_3 = "Porque é que isso acontece com os índices nessa estrutura que mencionei?"
    print(f"\n[Turno 3] Aluno: {pergunta_3}")
    resposta_3 = motor.enviar_mensagem(pergunta_3)
    print(f"Professor Agente:\n{resposta_3}")

    # Validação do Histórico
    print("\n=== Validação do Histórico de Conversa Guardado ===")
    historico = motor.obter_historico()

    # 3 interações (pergunta e resposta) = no mínimo 6 mensagens guardadas
    if historico and len(historico) >= 6:
        print("Sucesso: O histórico da conversa foi preservado na memória do modelo.")
        for msg in historico:
            # Tratamento de exibição para a estrutura de dados da API do Gemini
            papel = "Aluno" if getattr(msg, "role", "") == "user" else "Agente"

            try:
                texto = msg.parts[0].text if hasattr(msg, "parts") else str(msg)
            except AttributeError:
                texto = str(msg)

            print(f"- {papel}: {texto[:60].replace(chr(10), ' ')}...")
    else:
        print("Falha: O histórico não está a ser devidamente armazenado.")


if __name__ == "__main__":
    executar_teste_memoria()
