from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturoTimeoutError
import os
import sys
import time
import streamlit as st

# pra garantir que a raiz do nosso projeto esteja no sys.path independente de onde o streamlit for executado
raiz_projeto = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if os.path.isdir(os.path.join(raiz_projeto, "src")) and raiz_projeto not in sys.path:
    sys.path.insert(0, raiz_projeto)
elif os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

from src.bot.engine import MotorDialogo
from src.prompts.system_prompt_base import SYSTEM_INSTRUCTION

# Configuro o início da página aqui
st.set_page_config(
    page_title="IAplace - Professor Agente",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

MENSAGEM_BOAS_VINDAS = {
    "role": "assistant",
    "content": "Olá! Sou o **IAplace**. O que vamos estudar hoje?"
}


def inicializar_motor_dialogo():
    """
    Cria uma nova instância do MotorDialogo com a persona socrática.
    Retorna a tupla (motor, mensagem_erro).
    """
    try:
        motor = MotorDialogo(system_prompt=SYSTEM_INSTRUCTION)
        return motor, None
    except Exception as erro:
        return None, str(erro)


# aqui inicio as variaveis da sessao se nao existirem ainda
if "tokens_restantes" not in st.session_state:
    st.session_state.tokens_restantes = 12500
if "tema_selecionado" not in st.session_state:
    st.session_state.tema_selecionado = "Automático"
if "mensagens" not in st.session_state:
    st.session_state.mensagens = [MENSAGEM_BOAS_VINDAS]
if "processando" not in st.session_state:
    st.session_state.processando = False
if "motor_dialogo" not in st.session_state:
    motor_criado, erro_inicializacao = inicializar_motor_dialogo()
    st.session_state.motor_dialogo = motor_criado
    st.session_state.erro_motor = erro_inicializacao


# aqui eh a funcao qu eu carrego o css que ta no arquivo estilos.css
def carregar_estilos(caminho_do_arquivo):
    if os.path.exists(caminho_do_arquivo):
        with open(caminho_do_arquivo, "r", encoding="utf-8") as arquivo:
            st.markdown(f"<style>{arquivo.read()}</style>", unsafe_allow_html=True)


def chamar_servico_backend(motor, pergunta_usuario):
    """
    Envia a mensagem para a instância ativa do MotorDialogo no back-end.
    """
    if motor is None:
        return (
            "⚠️ O motor de diálogo não foi inicializado. "
            "Verifique se o arquivo `.env` contém a `GEMINI_API_KEY` válida."
        )
    return motor.enviar_mensagem(pergunta_usuario)


def consultar_ia_com_timeout(motor, pergunta_usuario, limite_segundos=10):
    """
    Executa a chamada ao back-end aplicando o gatilho de 10s do Risco T02.
    """
    executor = ThreadPoolExecutor(max_workers=1)
    tarefa = executor.submit(chamar_servico_backend, motor, pergunta_usuario)
    try:
        resposta = tarefa.result(timeout=limite_segundos)
        return resposta
    except FuturoTimeoutError:
        return (
            "⚠️ **Tempo limite excedido (timeout):** A resposta demorou mais de "
            "10 segundos para ser processada. Tente simplificar sua pergunta ou "
            "dividi-la em partes menores."
        )
    except Exception as erro:
        return f"⚠️ Ocorreu um erro inesperado ao consultar o assistente: `{erro}`"
    finally:
        executor.shutdown(wait=False)


def gerar_fluxo_resposta(texto_completo):
    """
    Gera a saída em fluxo (streaming) para o st.write_stream (EAP 1.3.6).
    """
    for palavra in texto_completo.split(" "):
        yield palavra + " "
        time.sleep(0.02)


# puxo o css
carregar_estilos("assets/estilos.css")

# layout da tela com as 3 colunas e a proporção pra cada uma
coluna_chat, coluna_margem, coluna_menu = st.columns([7.5, 0.5, 2])

# parte menu (direita)
with coluna_menu:
    st.markdown("### Seja Bem-vindo(a) ao IAplace!")
    st.divider()

    # parte das conversas (desabilitadas durante o processamento)
    st.markdown("#### 📂 Suas Conversas")
    st.button(
        "📝 Aula 01: Laços For",
        use_container_width=True,
        disabled=st.session_state.processando
    )
    st.button(
        "📝 Dúvida: Matrizes em Java",
        use_container_width=True,
        disabled=st.session_state.processando
    )

    if st.button(
        "➕ Nova Conversa",
        type="primary",
        use_container_width=True,
        disabled=st.session_state.processando
    ):
        st.session_state.mensagens = [MENSAGEM_BOAS_VINDAS]
        motor_criado, erro_inicializacao = inicializar_motor_dialogo()
        st.session_state.motor_dialogo = motor_criado
        st.session_state.erro_motor = erro_inicializacao
        st.rerun()

    st.divider()

    # pra deixar o token mais embaixo
    st.markdown("<br>" * 10, unsafe_allow_html=True)

    st.markdown("#### Tokens Restantes")
    porcentagem_tokens = max(0.0, min(1.0, st.session_state.tokens_restantes / 15000))
    st.progress(porcentagem_tokens)
    st.caption(f"Você ainda tem **{st.session_state.tokens_restantes:,}** tokens neste mês.")

# parte chat (esquerda)
with coluna_chat:
    st.markdown("## Tire suas dúvidas...")

    # exibo o alerta caso a chave da API nao tenha carregado na inicializacao
    if st.session_state.get("erro_motor"):
        st.error(f"Falha ao conectar com o back-end: {st.session_state.erro_motor}")

    container_de_mensagens = st.container(height=600)

    with container_de_mensagens:
        for mensagem in st.session_state.mensagens:
            with st.chat_message(mensagem["role"]):
                st.markdown(mensagem["content"])

        # se tiver uma pergunta aguardando resposta, exibo spinner e faz o fluxo
        if st.session_state.processando:
            ultima_pergunta = st.session_state.mensagens[-1]["content"]
            with st.chat_message("assistant"):
                with st.spinner("Analisando sua dúvida e preparando a explicação..."):
                    resposta_ia = consultar_ia_com_timeout(
                        st.session_state.motor_dialogo,
                        ultima_pergunta,
                        limite_segundos=10
                    )
                st.write_stream(gerar_fluxo_resposta(resposta_ia))

            st.session_state.mensagens.append({
                "role": "assistant",
                "content": resposta_ia
            })
            st.session_state.processando = False
            st.rerun()

    # barra de digitacao no rodape
    entrada_do_usuario = st.chat_input(
        "Digite sua dúvida aqui (ex: Como funciona um laço for?)",
        disabled=st.session_state.processando
    )

    if entrada_do_usuario:
        st.session_state.mensagens.append({
            "role": "user",
            "content": entrada_do_usuario
        })
        st.session_state.processando = True
        st.rerun()