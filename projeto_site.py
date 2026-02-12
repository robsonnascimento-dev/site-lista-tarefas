import streamlit as st
import defs_do_site as ds

st.title("Lista de Tarefas")

ds.inicializar_sistema()

opcao = st.radio("Escolha uma opção:", ["Cadastrar", "Login"])

usuario = st.text_input("Usuário")
senha = st.text_input("Senha", type="password")


if opcao == "Cadastrar":
    if st.button("Cadastrar"):
        ds.cadastrar(usuario, senha)

if opcao == "Login":
    if st.button("Entrar"):
        ds.login(usuario, senha)


# Se estiver logado
if st.session_state.logado:
    ds.area_logada()
