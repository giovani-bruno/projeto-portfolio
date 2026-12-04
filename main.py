import streamlit as st
from os import listdir

def main():
    paginas = [
        st.Page("Sobre.py", title="Sobre mim", icon=":material/person:"),
        st.Page("Certificados.py", title="Certificados", icon=":material/workspace_premium:"),
        st.Page("Leituras.py", title="Leituras", icon=":material/menu_book:"),
        st.Page("Projetos.py", title="Projetos", icon=":material/code:"),
        st.Page("Stark.py", title="Stark", icon=":material/smart_toy:")
        ]

    for pagina in listdir("projetos"):
        if not pagina.endswith(".py"):
            continue
        paginas.append(st.Page(f"projetos/{pagina}"))
    
    pg = st.navigation(paginas, position='hidden')
    
    pg.run()

def barra_navegacao():
    st.sidebar.page_link("Sobre.py")
    st.sidebar.page_link("Certificados.py")
    st.sidebar.page_link("Leituras.py")
    st.sidebar.page_link("Projetos.py")
    st.sidebar.page_link("Stark.py")

if __name__ == "__main__":
    main()