import streamlit as st
from main import barra_navegacao
from utils import tecnologias, carrossel_habilidades, grid_habilidades, fix_iframe_carrosel, css_formulario, carregar_imagem_base64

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

st.html(f"""
    {css_formulario}
    <form class="contact-form" action="https://formsubmit.co/{st.secrets['form_submit_code']}" method="POST">
        <div class="form-row">
            <input type="hidden" name="_template" value="table">
            <input type="text" name="name" placeholder="Seu nome" required>
            <input type="email" name="email" placeholder="Seu email" required>
        </div>
        <textarea name="message" placeholder="Sua mensagem aqui" required></textarea>
        <div class="button-container">
            <button type="submit">Enviar</button>
        </div>
    </form>
""")
