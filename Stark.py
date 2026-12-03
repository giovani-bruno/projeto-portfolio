import streamlit as st
from main import barra_navegacao
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.storage.chat_store import SimpleChatStore
from llama_index.core.memory import ChatMemoryBuffer
from tempfile import TemporaryDirectory
import os

st.set_page_config(page_title="Stark", layout="wide", page_icon="🤖")
barra_navegacao()

@st.cache_resource(show_spinner="Stark está acordando...")
def carregar_recursos():
    embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2", device="cpu")
    llm = Groq(model="llama-3.3-70b-versatile", api_key=st.secrets['API']['API_GROQ'])
    conteudo_stark = st.secrets['stark']['conteudo']
    
    with TemporaryDirectory() as temp_dir:
        arquivo_temp = os.path.join(temp_dir, "stark.md")
        with open(arquivo_temp, "w", encoding="utf-8") as f:
            f.write(conteudo_stark)
        
        documentos = SimpleDirectoryReader(temp_dir).load_data()
        index = VectorStoreIndex.from_documents(documentos, embed_model=embed_model)
        
    return index, llm

if "chat_store" not in st.session_state:
    st.session_state.chat_store = SimpleChatStore()

if "chat_memory" not in st.session_state:
    st.session_state.chat_memory = ChatMemoryBuffer.from_defaults(
        chat_store=st.session_state.chat_store,
        token_limit=3000
    )

index, llm = carregar_recursos()
chat_engine = index.as_chat_engine(
    llm=llm,
    chat_mode="condense_plus_context",
    memory=st.session_state.chat_memory
)

st.title("🤖 Stark")
st.markdown("Converse com uma IA treinada com informações sobre Giovani! Fique à vontade para perguntar sobre projetos, experiências, estudos, e muito mais.")

with st.expander("Sugestões de Perguntas"):
    st.markdown("""
        - Quais são as habilidades de Giovani?
        - Me conte curiosidades sobre Giovani.
        - O que é a LADS?
        - Como Giovani desenvolveu interesse por Ciência de Dados?
        - Por que seu nome é Stark?
    """)

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

try:
    if pergunta := st.chat_input("Digite sua pergunta:"):
        st.session_state.mensagens.append({"role": "user", "content": pergunta})
        with st.chat_message("user"):
            st.markdown(pergunta)

        with st.chat_message("assistant"):
            streaming_response = chat_engine.stream_chat(pergunta)
            resposta_completa = st.write_stream(streaming_response.response_gen)
            
        st.session_state.mensagens.append({"role": "assistant", "content": resposta_completa})
except Exception:
    st.error("Desculpe, houve um erro ao gerar a resposta. Tente novamente mais tarde ou contate o Giovani.")
