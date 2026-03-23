import os

import streamlit as st
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Configuração da Página
st.set_page_config(page_title="Universal RAG (Groq + Llama 3)", layout="centered")
st.title("🚀 Universal Intelligence (Free Edition)")
st.markdown("---")

# 2. Sidebar para a Chave da Groq
with st.sidebar:
    st.header("Configuração")
    groq_key = st.text_input("Insira sua Groq API Key", type="password")


# 3. Inicialização dos Embeddings (Roda no seu Acer)
@st.cache_resource  # Isso evita recarregar o modelo toda hora
def load_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")


embeddings = load_embeddings()

# 4. Upload e Processamento
uploaded_file = st.file_uploader("Suba um documento PDF", type="pdf")

if uploaded_file and groq_key:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner("Indexando documento localmente..."):
        loader = PyPDFLoader("temp.pdf")
        pages = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=600, chunk_overlap=100
        )
        chunks = text_splitter.split_documents(pages)

        # Cria banco vetorial em disco
        vector_db = Chroma.from_documents(
            documents=chunks, embedding=embeddings, persist_directory="./chroma_db"
        )
        st.success("Pronto! O que deseja saber?")

    # 5. Interface de Chat
    query = st.text_input("Sua pergunta:")

    if query:
        # Retrieval
        results = vector_db.similarity_search(query, k=3)
        context = "\n".join([res.page_content for res in results])

        # Generation com Groq
        llm = ChatGroq(model_name="llama-3.1-8b-instant", groq_api_key=groq_key)

        prompt = (
            f"Responda em Português usando o contexto: {context}\n\nPergunta: {query}"
        )
        response = llm.invoke(prompt)
        st.info(f"**Resposta:**\n\n{response.content}")

elif not groq_key:
    st.warning("⚠️ Por favor, insira sua Groq API Key na barra lateral para começar.")
