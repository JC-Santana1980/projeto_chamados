import streamlit as st
st.title("Sistema de chamados")

#Criar a lista de chamados
if "Chamados" not in st.session_state:
    st.session_state.chamados = []
#Abrir chamado
    st.subheader ("Abrir chamado")
    titulo = st.text_input ("Titulo do chamado")
    descricao = st.text_area ("Descricao de servico")

#Botao
if st.button("Abrir Chamado"):
    if titulo != "" and descricao != "":
        chamado = {
            "titulo": titulo ,
            "descricao": descricao ,
            "status": "Aberto"
        }
        st.session_state.chamados.append(chamado)
        st.success("Chamado aberto com sucesso")
        
