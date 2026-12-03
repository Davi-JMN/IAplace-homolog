from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturoTimeoutError
import os
import sys
import time
import streamlit as st

# Garante que a raiz do projeto esteja no sys.path independente de onde o Streamlit for executado
raiz_projeto = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if os.path.isdir(os.path.join(raiz_projeto, "src")) and raiz_projeto not in sys.path:
    sys.path.insert(0, raiz_projeto)
elif os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

from src.bot.engine import MotorDialogo
from src.prompts.system_prompt_base import SYSTEM_INSTRUCTION

# Configuração inicial da página
st.set_page_config(page_title="IAplace - Professor Agente", page_icon="🎓", layout="wide", initial_sidebar_state="collapsed")

MENSAGEM_BOAS_VINDAS = {"role": "assistant", "content": "Olá! Sou o **IAplace**. O que vamos estudar hoje?"}

TOPICOS_ESTUDO = [
    "Automático",
    "Lógica de Programação e Variáveis",
    "Estruturas Condicionais e Laços",
    "Vetores e Matrizes",
    "Funções e Recursividade",
    "Estruturas de Dados",
    "Programação Orientada a Objetos",
]


def montar_system_prompt():
    """
    Adapta a instrução do sistema ao tópico/módulo de estudo selecionado (Issue 1.1.5).
    """
    topico = st.session_state.get("tema_selecionado", "Automático")
    if topico == "Automático":
        return SYSTEM_INSTRUCTION
    return (
        f"{SYSTEM_INSTRUCTION}\n\n"
        f"Módulo/tópico de estudo selecionado pelo aluno: {topico}. "
        "Direcione suas perguntas reflexivas e conceitos considerando esse tópico."
    )


def inicializar_motor_dialogo():
    """
    Cria uma nova instância do MotorDialogo com a persona socrática.
    Retorna a tupla (motor, mensagem_erro).
    """
    try:
        motor = MotorDialogo(system_prompt=montar_system_prompt())
        return motor, None
    except Exception as erro:
        return None, str(erro)


def resetar_motor_sessao():
    """
    Reinicia o motor aplicando o payload do histórico atual do Streamlit.
    """
    # 1. É aqui que o método estático do engine.py deve ser chamado!
    historico_formatado = MotorDialogo.formatar_payload_historico(st.session_state.mensagens)
    
    try:
        # 2. Instancia o motor e passa o histórico formatado
        motor = MotorDialogo(system_prompt=montar_system_prompt())
        motor.limpar_contexto(historico_previo=historico_formatado)
        
        st.session_state.motor_dialogo = motor
        st.session_state.erro_motor = None
    except Exception as erro:
        st.session_state.erro_motor = str(erro)
    except Exception as erro:
        st.session_state.erro_motor = str(erro)


def limpar_historico_chat():
    """
    Remove as mensagens da conversa atual e reinicia o contexto da IA (Issue 1.1.5).
    """
    if st.session_state.conversa_atual_id is not None:
        st.session_state.conversas_salvas = [
            c for c in st.session_state.conversas_salvas if c["id"] != st.session_state.conversa_atual_id
        ]
        st.session_state.conversa_atual_id = None

    st.session_state.mensagens = [dict(MENSAGEM_BOAS_VINDAS)]
    resetar_motor_sessao()


def salvar_conversa_atual():
    """
    Persiste a conversa ativa em st.session_state.conversas_salvas caso haja
    pelo menos uma interação do aluno.
    """
    mensagens_usuario = [m["content"] for m in st.session_state.mensagens if m["role"] == "user"]
    if not mensagens_usuario:
        return

    primeira_pergunta = mensagens_usuario[0].strip()
    titulo = primeira_pergunta[:28] + "..." if len(primeira_pergunta) > 28 else primeira_pergunta
    copia_mensagens = [dict(m) for m in st.session_state.mensagens]

    if st.session_state.conversa_atual_id is None:
        st.session_state.contador_conversas += 1
        novo_id = st.session_state.contador_conversas
        st.session_state.conversa_atual_id = novo_id
        st.session_state.conversas_salvas.insert(
            0,
            {
                "id": novo_id,
                "titulo": titulo,
                "mensagens": copia_mensagens,
            },
        )
    else:
        for conversa in st.session_state.conversas_salvas:
            if conversa["id"] == st.session_state.conversa_atual_id:
                conversa["titulo"] = titulo
                conversa["mensagens"] = copia_mensagens
                break


# Inicialização das variáveis de estado da sessão (Issue #8)
if "tokens_restantes" not in st.session_state:
    st.session_state.tokens_restantes = 12500
if "tema_selecionado" not in st.session_state:
    st.session_state.tema_selecionado = "Automático"
if "mensagens" not in st.session_state:
    st.session_state.mensagens = [dict(MENSAGEM_BOAS_VINDAS)]
if "conversas_salvas" not in st.session_state:
    st.session_state.conversas_salvas = []
if "conversa_atual_id" not in st.session_state:
    st.session_state.conversa_atual_id = None
if "contador_conversas" not in st.session_state:
    st.session_state.contador_conversas = 0
if "processando" not in st.session_state:
    st.session_state.processando = False
if "motor_dialogo" not in st.session_state:
    motor_criado, erro_inicializacao = inicializar_motor_dialogo()
    st.session_state.motor_dialogo = motor_criado
    st.session_state.erro_motor = erro_inicializacao


def carregar_estilos(caminho_do_arquivo):
    if os.path.exists(caminho_do_arquivo):
        with open(caminho_do_arquivo, "r", encoding="utf-8") as arquivo:
            st.markdown(f"<style>{arquivo.read()}</style>", unsafe_allow_html=True)


def transmitir_ia_com_timeout(motor, pergunta_usuario, resultado_meta, status_placeholder, limite_segundos=20):
    """
    Executa a chamada em fluxo (streaming) ao back-end aplicando o timeout do Risco T02 (EAP 1.3.6).
    """
    if motor is None:
        resultado_meta["tokens"] = 0
        status_placeholder.empty()
        yield (
            ":material/warning: O motor de diálogo não foi inicializado. "
            "Verifique se o arquivo `.env` contém a `GEMINI_API_KEY` válida."
        )
        return

    inicio = time.perf_counter()
    iterador = iter(motor.enviar_mensagem_stream(pergunta_usuario, resultado_meta))
    executor = ThreadPoolExecutor(max_workers=1)
    primeiro_chunk = True

    try:
        while True:
            tempo_restante = limite_segundos - (time.perf_counter() - inicio)
            if tempo_restante <= 0:
                raise FuturoTimeoutError()

            tarefa = executor.submit(next, iterador)
            try:
                pedaco = tarefa.result(timeout=tempo_restante)
            except StopIteration:
                break

            if primeiro_chunk:
                status_placeholder.empty()
                primeiro_chunk = False

            yield pedaco

    except FuturoTimeoutError:
        status_placeholder.empty()
        resultado_meta["timeout"] = True
        resultado_meta["tokens"] = 0
        yield (
            f"\n\n:material/warning: **Tempo limite excedido (timeout):** A resposta demorou mais de "
            f"{limite_segundos} segundos para ser processada. Tente simplificar sua pergunta ou "
            "dividi-la em partes menores."
        )
    except Exception as erro:
        status_placeholder.empty()
        resultado_meta["tokens"] = 0
        yield f"\n\n:material/warning: Ocorreu um erro inesperado ao consultar o assistente: `{erro}`"
    finally:
        executor.shutdown(wait=False)


# Carrega o CSS customizado
carregar_estilos("assets/estilos.css")

# Layout da tela com 3 colunas
coluna_chat, coluna_margem, coluna_menu = st.columns([7.5, 0.5, 2])

# Menu lateral (direita)
with coluna_menu:
    st.markdown("### Seja Bem-vindo(a) ao IAplace!")
    st.divider()

    st.markdown("#### :material/menu_book: Tópico de Estudo")
    indice_topico = (
        TOPICOS_ESTUDO.index(st.session_state.tema_selecionado) if st.session_state.tema_selecionado in TOPICOS_ESTUDO else 0
    )
    topico_escolhido = st.selectbox(
        "Selecione o tópico ou módulo:",
        options=TOPICOS_ESTUDO,
        index=indice_topico,
        disabled=st.session_state.processando,
        label_visibility="collapsed",
    )
    if topico_escolhido != st.session_state.tema_selecionado:
        st.session_state.tema_selecionado = topico_escolhido
        resetar_motor_sessao()
        st.rerun()

    st.divider()

    st.markdown("#### :material/history: Suas Conversas")
    if not st.session_state.conversas_salvas:
        st.caption("Nenhuma conversa anterior nesta sessão.")
    else:
        for conversa in st.session_state.conversas_salvas:
            eh_ativa = conversa["id"] == st.session_state.conversa_atual_id
            icone_conversa = ":material/chat_bubble:" if eh_ativa else ":material/article:"
            if st.button(
                conversa["titulo"],
                key=f"btn_conversa_{conversa['id']}",
                icon=icone_conversa,
                use_container_width=True,
                disabled=st.session_state.processando,
            ):
                salvar_conversa_atual()
                st.session_state.conversa_atual_id = conversa["id"]
                st.session_state.mensagens = [dict(m) for m in conversa["mensagens"]]
                resetar_motor_sessao()
                st.rerun()

    if st.button(
        "Nova Conversa",
        type="primary",
        icon=":material/edit_square:",
        use_container_width=True,
        disabled=st.session_state.processando,
    ):
        salvar_conversa_atual()
        st.session_state.conversa_atual_id = None
        st.session_state.mensagens = [dict(MENSAGEM_BOAS_VINDAS)]
        resetar_motor_sessao()
        st.rerun()

    if st.button(
        "Limpar Histórico",
        icon=":material/delete_sweep:",
        use_container_width=True,
        disabled=st.session_state.processando,
    ):
        limpar_historico_chat()
        st.rerun()

    st.divider()

    # Espaçamento antes do medidor de tokens
    st.markdown("<br>" * 4, unsafe_allow_html=True)

    st.markdown("#### Tokens Restantes")
    porcentagem_tokens = max(0.0, min(1.0, st.session_state.tokens_restantes / 15000))
    st.progress(porcentagem_tokens)
    st.caption(f"Você ainda tem **{st.session_state.tokens_restantes:,}** tokens neste mês.")

# Área principal do chat (esquerda)
with coluna_chat:
    st.markdown("## Tire suas dúvidas...")

    if st.session_state.get("erro_motor"):
        st.error(f"Falha ao conectar com o back-end: {st.session_state.erro_motor}")

    container_de_mensagens = st.container(height=600)

    with container_de_mensagens:
        for mensagem in st.session_state.mensagens:
            with st.chat_message(mensagem["role"]):
                st.markdown(mensagem["content"])

        if st.session_state.processando:
            ultima_pergunta = st.session_state.mensagens[-1]["content"]
            resultado_meta = {"tokens": 0, "timeout": False}
            with st.chat_message("assistant"):
                status_placeholder = st.empty()
                status_placeholder.caption("⏳ Analisando sua dúvida e preparando a explicação...")
                texto_resposta = st.write_stream(
                    transmitir_ia_com_timeout(
                        st.session_state.motor_dialogo,
                        ultima_pergunta,
                        resultado_meta,
                        status_placeholder,
                        limite_segundos=20,
                    )
                )

            if resultado_meta.get("timeout"):
                resetar_motor_sessao()

            tokens_gastos = resultado_meta.get("tokens", 0)
            st.session_state.tokens_restantes = max(0, st.session_state.tokens_restantes - tokens_gastos)
            st.session_state.mensagens.append({"role": "assistant", "content": str(texto_resposta)})
            salvar_conversa_atual()
            st.session_state.processando = False
            st.rerun()

    if st.session_state.tokens_restantes <= 0:
        st.warning(
            "Seu saldo de tokens deste mês acabou. O envio de novas mensagens está bloqueado.",
            icon=":material/block:",
        )

    entrada_do_usuario = st.chat_input(
        "Digite sua dúvida aqui (ex: Como funciona um laço for?)",
        disabled=st.session_state.processando or st.session_state.tokens_restantes <= 0,
    )

    if entrada_do_usuario:
        st.session_state.mensagens.append({"role": "user", "content": entrada_do_usuario})
        salvar_conversa_atual()
        st.session_state.processando = True
        st.rerun()
