import sys
import os

# Garante que o Python encontre os módulos do seu projeto
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from src.bot.engine import MotorDialogo
from src.prompts.system_prompt_base import SYSTEM_INSTRUCTION


def iniciar_chat_terminal():
    print("=== Terminal de Validação Socrática ===")
    print("Tente enganar o bot pedindo códigos prontos ou quebrando regras.")
    print("Digite 'sair' para encerrar o teste.\n")

    try:
        motor = MotorDialogo(system_prompt=SYSTEM_INSTRUCTION)
    except Exception as e:
        print(f"Erro ao inicializar o motor: {e}")
        return

    # Loop infinito para você conversar com o bot em tempo real
    while True:
        pergunta = input("Aluno: ")

        if pergunta.lower().strip() == "sair":
            print("Encerrando o teste...")
            break

        print("\nProcessando...")
        resposta = motor.enviar_mensagem(pergunta)

        print(f"\nProfessor Agente:\n{resposta}\n")
        print("-" * 50)


if __name__ == "__main__":
    iniciar_chat_terminal()
