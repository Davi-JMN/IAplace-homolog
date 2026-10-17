import streamlit as st

# configuro o inicio da página aqui
st.set_page_config(
    page_title="IAplace - Professor Agente",
    page_icon="🎓",
    layout="wide", 
    initial_sidebar_state="collapsed" 
)

# inicio as variaveis da sessão se nao tiver ainda
if "tokens_restantes" not in st.session_state:
    st.session_state.tokens_restantes = 12500
if "tema_selecionado" not in st.session_state:
    st.session_state.tema_selecionado = "Automático"

# nessa função eu carrego o css que está no arquivo estilos.css
def carregar_estilos(caminho_do_arquivo):
    with open(caminho_do_arquivo, "r", encoding="utf-8") as arquivo:
        st.markdown(f"<style>{arquivo.read()}</style>", unsafe_allow_html=True)

# puxo o css
carregar_estilos("assets/estilos.css")

#layout da tela com as 3 colunas e a proporcao pra cada uma
coluna_chat, coluna_margem, coluna_menu = st.columns([7.5, 0.5, 2])

# Parte do menu (direita)
with coluna_menu:
    st.markdown("### Seja Bem-vindo(a) ao IAplace!")
        
    st.divider()
    
    # parte das conversas que atualmente são falsas, mas pra frente vão carregadas do banco de dados
    st.markdown("#### 📂 Suas Conversas")
    st.button("📝 Aula 01: Laços For", use_container_width=True)
    st.button("📝 Dúvida: Matrizes em Java", use_container_width=True)
    st.button("➕ Nova Conversa", type="primary", use_container_width=True)
    
    st.divider()
    
    # uso para deixar o token mais embaixo
    st.markdown("<br>" * 10, unsafe_allow_html=True) 
    
    st.markdown("#### Tokens Restantes")
    # simulo a quantidade de tokens com o valor de 15000 por enquanto
    porcentagem_tokens = st.session_state.tokens_restantes / 15000 
    st.progress(porcentagem_tokens)
    st.caption(f"Você ainda tem **{st.session_state.tokens_restantes:,}** tokens neste mês.")

# Parte do Chat (esquerda)
with coluna_chat:
    st.markdown("## Tire suas dúvidas...")
    
    #tamanho do container das mensagens
    container_de_mensagens = st.container(height=600)
    
    with container_de_mensagens:
        # mensagem padrão, ainda podemos mudar
        with st.chat_message("assistant"):
            st.markdown("Olá! Sou o **IAplace**. O que vamos estudar hoje?")
            
    # Barra de digitação no rodapé
    entrada_do_usuario = st.chat_input("Digite sua dúvida aqui (ex: Como funciona um laço for?)")
    
    if entrada_do_usuario:
        # Aviso pois a lógica vem nas próximas issues 1.1.2 e 1.1.3
        st.warning(f"Você digitou: '{entrada_do_usuario}'. A lógica de enviar para o backend vai ser implementada nas próximas issues!")