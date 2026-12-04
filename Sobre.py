import re
import streamlit as st
from main import barra_navegacao
from utils import tecnologias, carrossel_habilidades, grid_habilidades, fix_iframe_carrosel, enviar_email_contato, carregar_imagem_base64

st.set_page_config(page_title="Sobre", layout='wide')
barra_navegacao()

st.title("Olá, me chamo Giovani 👋🏻")
col1, col2 = st.columns([0.15, 1])
with col1:
    st.image("imagens/giovani.jpeg", width=200)
    c1, c2, c3 = st.columns(3)
    c1.markdown(
        f"""<a href="https://www.linkedin.com/in/giovani-bruno-dos-santos-costa/" target="_blank" rel="noopener noreferrer">
        <img src="data:image/png;base64,{carregar_imagem_base64('imagens/logos/linkedin.png')}" width="50">
        </a>""",
        unsafe_allow_html=True
    )
    c2.markdown(
        f"""<a href="https://github.com/giovani-bruno" target="_blank" rel="noopener noreferrer">
        <img src="data:image/png;base64,{carregar_imagem_base64('imagens/logos/github.png')}" width="50">
        </a>""",
        unsafe_allow_html=True
    )
    c3.markdown(
        f"""<a href="https://www.instagram.com/giovanibrn_/" target="_blank" rel="noopener noreferrer">
        <img src="data:image/png;base64,{carregar_imagem_base64('imagens/logos/instagram.png')}" width="50">
        </a>""",
        unsafe_allow_html=True
    )
with col2:
    st.write("""
        Sou bacharel em Ciência da Computação pela UNAMA, apaixonado por dados, programação e inteligência artificial — principalmente 
        por transformar essas ferramentas em soluções práticas para problemas reais.

        Atualmente, sou estagiário no **Ministério Público do Pará (MPPA)**, onde tive a oportunidade de me destacar desenvolvendo 
        projetos que automatizaram e otimizaram praticamente todo o meu setor com o uso de IA, trazendo ganhos expressivos de 
        produtividade e eficiência para a equipe.

        Gosto de construir coisas do zero, criar sistemas inteligentes, automatizar processos e explorar novas tecnologias. 
        Aqui no portfólio você encontra os projetos, leituras e certificações que fazem parte dessa jornada.
    """)
st.divider()

st.subheader("💼 Experiência")
st.markdown("""
**Ministério Público do Pará (MPPA)** — *Estagiário* *(Atual)*
- Otimização e automação de processos do setor utilizando Python e Inteligência Artificial.
- Desenvolvimento de soluções internas que automatizaram praticamente todo o fluxo da área, eliminando tarefas manuais repetitivas e aumentando significativamente a produtividade da equipe.

**Indústrias Reunidas Raymundo da Fonte** — *Jovem Aprendiz (Suporte de TI)*
- Atuação em suporte de TI no atendimento e resolução de demandas técnicas.
- Desenvolvimento de soluções com Inteligência Artificial voltadas à otimização de processos internos.
""")
st.divider()

st.subheader("🎓 Formação")
col1, col2 = st.columns([0.2, 1])
col1.image("imagens/logos/unama.png", width=150)
col2.subheader("UNAMA - Universidade da Amazônia")
col2.write("Bacharelado, Ciência da Computação (2023 - 2026)")
col2.write("Concluído.")
st.divider()

st.subheader("⚒️ Habilidades")

habilidades = [
    "Python", "Power BI", "Excel", "SQL", "PostgreSQL", "SQLite", "SQLAlchemy",
    "AWS", "Docker", "Linux", "Git", "GitHub",
    "Pandas", "NumPy", "Matplotlib", "Seaborn", "Plotly", "Altair", "Dash",
    "Streamlit", "FastAPI", "Pydantic", "Scikit-learn", "TensorFlow", "Keras",
    "Scipy", "statsmodels", "Selenium", "BeautifulSoup",
    "N8N", "CrewAI", "Hugging Face", "LangChain",
    "Agno", "LlamaIndex", "Groq", "Gemini"
]

fix_iframe_carrosel()
carrossel_habilidades(tecnologias, habilidades)

if st.toggle("Exibir tudo"):
    grid_habilidades(tecnologias, habilidades)

st.divider()

st.subheader("📨 Entre em contato")
st.caption(
    "🔒 Envio seguro e privado — passe o mouse no ícone ao lado para saber como funciona.",
    help=(
        "Sua mensagem é transmitida de forma criptografada (SSL/TLS) diretamente do servidor "
        "do portfólio para o meu e-mail pessoal via SMTP do Gmail, sem intermediários ou serviços "
        "de terceiros. Seus dados não são armazenados em nenhum banco de dados, não são compartilhados "
        "e são utilizados exclusivamente para responder ao seu contato."
    ),
)

with st.form("form_contato", clear_on_submit=True):
    col_nome, col_email = st.columns(2)
    with col_nome:
        nome = st.text_input("Seu nome", placeholder="Digite seu nome")
    with col_email:
        email = st.text_input("Seu e-mail", placeholder="seuemail@exemplo.com")
    mensagem = st.text_area("Sua mensagem", placeholder="Escreva sua mensagem aqui...", height=140)
    enviado = st.form_submit_button("Enviar mensagem", type="primary", icon="📨")

if enviado:
    if not nome.strip() or not email.strip() or not mensagem.strip():
        st.warning("Por favor, preencha nome, e-mail e mensagem antes de enviar.")
    elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email.strip()):
        st.warning("Por favor, informe um endereço de e-mail válido.")
    else:
        try:
            with st.spinner("Enviando mensagem..."):
                enviar_email_contato(nome, email, mensagem)
            st.success("Mensagem enviada com sucesso! Em breve entrarei em contato.")
        except KeyError:
            st.error("O envio de e-mails ainda não foi configurado nos Secrets do aplicativo.")
        except Exception:
            st.error("Não foi possível enviar a mensagem no momento. Tente novamente mais tarde ou entre em contato pelo LinkedIn.")
