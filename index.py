import streamlit as st
st.title("Sistema de chamados")

#Criar a lista de chamados
if "chamados" not in st.session_state:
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
        
st.subheader("Lista de chamados")
if len(st.session_state.chamados) == 0 :
    st.warning ("Nenhum chamado aberto")
else:
    for i,chamado in enumerate(st.session_state.chamados):
        st.write(f"{chamado["titulo"]}")
        st.write(f"Descricao:{chamado["descricao"]}")
        st.write(f"Status:{chamado["status"]}")

     #Alterar Status
        novo_status = st.selectbox(
             "Alterar Status",
            ["Aberto","Em andamento", "Finalizado"] ,
            key= f"status{i}"   

         )
    
        #Botao para alterar
        if st.button("Atualizar Status", key=f"btn{i}"):
             st.session_state.chamados[i] ["status"] = novo_status
             st.success ("Status Atualizado! ")
             st.rerun()
        st.divider()



