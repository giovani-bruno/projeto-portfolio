import streamlit as st
from main import barra_navegacao
from utils import tecnologias, adicionar_tecnologia, botao_voltar

st.set_page_config(layout='wide', page_title="Sistema de Gestão de Cadastros")
barra_navegacao()
botao_voltar()

st.title("Sistema de Gestão de Cadastros")

st.write("""Este foi um **projeto freelance (remunerado)** desenvolvido sob demanda para uma equipe que precisava de 
         uma plataforma centralizada, segura e intuitiva para gerenciar, organizar e acompanhar cadastros de pessoas 
         distribuídos por diferentes frentes de atuação e regiões.""")

st.write("""Antes da solução, o controle dos registros ficava fragmentado e difícil de auditar, sem separação clara 
         de permissões entre os membros da equipe nem uma visão consolidada do volume de cadastros em tempo real. 
         O cliente precisava de um sistema simples para operadores do dia a dia, mas com controle administrativo 
         rigoroso e acompanhamento analítico imediato.""")

st.write("Para atender a essa necessidade de ponta a ponta, desenvolvi uma aplicação web completa com banco de dados em nuvem e instalador próprio para Windows:")

st.write("""1. **Módulos Segmentados de Cadastro:** A plataforma foi dividida em quatro módulos independentes 
         (*Individual*, *Região Metropolitana*, *Interior* e *Saúde*), com formulários padronizados, validação 
         de dados com **Pydantic**, padronização de localidades/bairros e suporte à manipulação/exportação com Excel.""")

st.write("""2. **Autenticação Segura e Controle de Permissões (RBAC):** Implementei um sistema de login com senhas 
         protegidas por hash **bcrypt** e perfis granulares de acesso (*Master*, *Cadastrar* e *Visualizar* por módulo), 
         além de telas administrativas exclusivas para gerenciamento de usuários/senhas e consulta de **Logs de Auditoria**.""")

st.write("""3. **Dashboard Global e Busca Rápida Unificada:** O painel administrativo consolida automaticamente os 
         dados de todos os módulos em tempo real com cartões de KPIs e gráficos interativos em **Altair**. Também conta 
         com uma **Busca Rápida** na barra lateral que pesquisa instantaneamente em todas as bases (por nome, telefone, 
         bairro e demais campos) exibindo os resultados em modal.""")

st.write("""4. **Banco de Dados em Nuvem, Modo Teste e Confiabilidade:** Toda a persistência é feita em **PostgreSQL** 
         em nuvem (Supabase) via `psycopg2`, garantindo acesso sincronizado pela equipe. O sistema inclui verificação 
         automática de conectividade na inicialização e um **Modo de Teste** exclusivo para administradores validarem 
         fluxos em memória sem alterar a base real.""")

st.write("""5. **Distribuição Simplificada com Instalador Windows:** Para que a equipe pudesse utilizar o sistema 
         sem instalar Python ou configurar dependências, automatizei o empacotamento via **PowerShell** (utilizando 
         *Python Embeddable*) e criei um instalador nativo para Windows com **Inno Setup**, além de um mecanismo limpo 
         de inicialização e encerramento direto pela interface.""")

st.write("""Este projeto foi inteiramente desenvolvido por mim sob encomenda — desde o levantamento de requisitos 
         com a equipe cliente até a modelagem do banco, desenvolvimento, empacotamento e entrega em produção.""")

st.write("""Por se tratar de um projeto privado contratado por terceiros, o código-fonte e as telas reais não podem 
         ser compartilhados publicamente por questões de confidencialidade.""")

st.divider()

st.subheader("Tecnologias Utilizadas")
col1, col2, col3 = st.columns(3)

adicionar_tecnologia(
    tecnologias['Python'],
    "Linguagem principal utilizada na lógica da aplicação, autenticação com bcrypt, auditoria, launcher local e automação de build.",
    200, col1
)

adicionar_tecnologia(
    tecnologias['Streamlit'],
    "Framework utilizado para construir a interface multipágina com controle dinâmico de rotas por perfil, modal de busca rápida e painel administrativo.",
    200, col2
)

adicionar_tecnologia(
    tecnologias['PostgreSQL'],
    "Banco de dados relacional em nuvem (via psycopg2) utilizado para armazenar de forma segura os cadastros, perfis de acesso e trilhas de auditoria.",
    200, col3
)

adicionar_tecnologia(
    tecnologias['Pandas'],
    "Biblioteca utilizada para consolidar os dados de todos os módulos, alimentar o dashboard global e dar suporte à exportação de planilhas (OpenPyXL).",
    200, col1
)

adicionar_tecnologia(
    tecnologias['Altair'],
    "Biblioteca utilizada para construir os gráficos interativos e visualizações analíticas do dashboard gerencial.",
    190, col2
)

adicionar_tecnologia(
    tecnologias['Pydantic'],
    "Biblioteca utilizada para estruturar e validar os modelos de dados, garantindo consistência nas informações cadastradas.",
    200, col3
)

st.divider()

st.write("""Esse trabalho foi uma experiência muito marcante como projeto remunerado sob demanda: exigiu atenção a 
         requisitos reais de segurança, controle de acesso, usabilidade para usuários não técnicos e entrega profissional 
         com instalador pronto para uso.""")
