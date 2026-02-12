import streamlit as st


def inicializar_sistema():
    if "usuarios" not in st.session_state:
        st.session_state.usuarios = {}

    if "logado" not in st.session_state:
        st.session_state.logado = False

    if "usuario_atual" not in st.session_state:
        st.session_state.usuario_atual = None


# ---------------- CADASTRO ----------------
def cadastrar(usuario, senha):

    if usuario.strip() == "" or senha.strip() == "":
        st.error("Preencha todos os campos.")
        return

    if usuario in st.session_state.usuarios:
        st.warning("Usuário já existe.")
        return

    st.session_state.usuarios[usuario] = {
        "senha": senha,
        "tarefas": []
    }

    st.success("Cadastro realizado com sucesso.")


# ---------------- LOGIN ----------------
def login(usuario, senha):

    if usuario.strip() == "" or senha.strip() == "":
        st.error("Preencha todos os campos.")
        return

    if usuario not in st.session_state.usuarios:
        st.error("Usuário não encontrado.")
        return

    if st.session_state.usuarios[usuario]["senha"] != senha:
        st.error("Senha incorreta.")
        return

    st.session_state.logado = True
    st.session_state.usuario_atual = usuario
    st.success("Login realizado com sucesso.")


# ---------------- TAREFAS ----------------
def area_logada():

    usuario = st.session_state.usuario_atual

    st.subheader(f"Bem-vindo, {usuario}")

    nova_tarefa = st.text_input("Digite uma tarefa")

    if st.button("Adicionar tarefa"):
        if nova_tarefa.strip() == "":
            st.warning("Digite uma tarefa válida.")
        else:
            st.session_state.usuarios[usuario]["tarefas"].append(nova_tarefa)

    st.subheader("Suas tarefas")

    tarefas = st.session_state.usuarios[usuario]["tarefas"]

    if tarefas:
        for t in tarefas:
            st.checkbox(t)
    else:
        st.write("Lista vazia.")
