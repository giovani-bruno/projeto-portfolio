import streamlit as st
from main import barra_navegacao
from utils import tecnologias, adicionar_tecnologia, botao_voltar

st.set_page_config(layout='wide', page_title="Central de Gestão de Análises Técnicas e Eventos")
barra_navegacao()
botao_voltar()

st.title("Central de Gestão de Análises Técnicas e Eventos")

st.write("""A **Central de Gestão de Análises Técnicas e Eventos** é uma plataforma web com Inteligência Artificial que 
         idealizei e desenvolvi durante o meu estágio no **Centro de Apoio Operacional Técnico (CAOTEC)** do 
         **Ministério Público do Estado do Pará (MPPA)**. O sistema foi criado para modernizar e automatizar grande parte 
         da rotina operacional do **CAOTEC** e do **Grupo de Apoio Técnico Interdisciplinar (GATI)**, integrando o acervo 
         histórico de **2020 a 2026** em uma interface web unificada.""")

st.write("""Antes da ferramenta, o controle de numeração, distribuição, consulta, edição e consolidação de **Análises 
         Técnicas (AT)** e **Participações em Eventos (PE)** era feito diretamente em múltiplas planilhas anuais com 
         estruturas diferentes ao longo dos anos. Além de consumir boa parte do tempo da equipe, o processo manual tornava 
         difícil cruzar o histórico completo, evitar conflitos quando vários operadores trabalhavam simultaneamente e 
         gerar indicadores confiáveis em tempo real.""")

st.write("Para transformar esse fluxo com foco em produtividade, integridade dos dados e segurança da informação, estruturei a plataforma em módulos integrados:")

st.write("""1. **Distribuição Inteligente de Números (AT e PE):** Automatiza a concessão de numeração com suporte a 
         relações `1:1`, `1:N` e `N:M` entre números, técnicos e protocolos ATEC obrigatórios. Conta com sincronização 
         ao vivo entre operadores, registro do responsável no histórico e um **interpretador com IA** que lê pedidos 
         colados diretamente do WhatsApp, preenche os dados automaticamente e gera a mensagem padronizada de resposta.""")

st.write("""2. **Consulta Unificada e Edição Assistida por IA (2020–2026):** Unifica 7 planilhas históricas (com 3 esquemas 
         distintos) em uma base local indexada em **SQLite** (com arquitetura preparada para **PostgreSQL**), permitindo 
         buscas instantâneas por ano, modalidade, número, protocolo ou técnico, além de edições individuais ou em lote 
         descritas em linguagem natural — sempre exibindo uma prévia detalhada para validação humana antes de salvar.""")

st.write("""3. **Perguntar aos Dados (IA Isolada com Privacidade Máxima):** Permite consultar todo o histórico em linguagem 
         natural (como *"Quem realizou a análise X?"*, *"Existem registros duplicados?"* ou *"Há lacunas na numeração?"*). 
         Por segurança da informação, a **Gemini API** recebe apenas a frase da pergunta para traduzi-la em um filtro JSON 
         estruturado — **nenhum dado das planilhas ou do banco sai do sistema**, e toda a execução ocorre 100% localmente 
         e de forma determinística.""")

st.write("""4. **Painel de Indicadores Estratégicos:** Consolida KPIs e gráficos interativos (Altair) com evolução anual, 
         distribuição por modalidade (AT e PE), região, especialidade e participação do corpo técnico.""")

st.write("""5. **Segurança, Gravação Cirúrgica e Testes Automatizados:** Cada gravação gera backup automático prévio e 
         atualiza as planilhas Excel preservando integralmente sua estrutura e formatação original, com trilha de auditoria, 
         ambiente de testes isolado e suíte completa de testes automatizados cobrindo todas as camadas da aplicação.""")

st.write("""Este projeto foi inteiramente idealizado, arquitetado e desenvolvido por mim a partir da identificação de 
         necessidades reais do setor, automatizando grande parte do trabalho diário da equipe.""")

st.write("""Por se tratar de um sistema interno desenvolvido para o órgão, o código-fonte está armazenado em um 
         repositório privado no GitHub e não pode ser compartilhado publicamente devido a questões de confidencialidade.""")

st.divider()

st.subheader("📰 Destaque no Portal do MPPA e Apresentações Institucionais")
st.write("""O sistema foi apresentado por mim em **duas reuniões consecutivas**: no dia **1º de dezembro de 2026**, 
         apresentei a solução inicialmente para a equipe do meu próprio setor (CAOTEC), que gostou tanto do resultado 
         que fez questão de agendar uma segunda apresentação já para o dia seguinte. Assim, em **2 de dezembro de 2026**, 
         apresentei oficialmente a plataforma à Diretoria do **Departamento de Tecnologia da Informação (DTI)** e ao 
         **Departamento de Análise e Programação (DAP)** do MPPA, junto à coordenação do CAOTEC e à equipe técnica.""")

st.write("""O projeto recebeu matéria oficial de destaque no portal do Ministério Público do Pará, ressaltando o avanço 
         na modernização das análises técnicas do CAOTEC e do GATI ao unir automação, gestão da informação e Inteligência 
         Artificial com rigoroso foco em segurança e integridade dos dados.""")

st.link_button(
    "Ler notícia completa no Portal do MPPA",
    "https://www2.mppa.mp.br/noticias/caotec-apresenta-sistema-com-inteligencia-artificial-para-modernizar-analises-tecnicas-do-mppa.htm",
    icon="📰"
)

st.divider()

st.subheader("Tecnologias Utilizadas")
col1, col2, col3 = st.columns(3)

adicionar_tecnologia(
    tecnologias['Python'],
    "Linguagem base de toda a arquitetura em camadas (serviços de domínio, leitor multi-schema, regras de negócio, auditoria e testes automatizados).",
    200, col1
)

adicionar_tecnologia(
    tecnologias['Streamlit'],
    "Framework utilizado para construir a interface web multipágina com sincronização ao vivo, pré-visualização de alterações e painéis interativos.",
    200, col2
)

adicionar_tecnologia(
    tecnologias['Gemini'],
    "API de IA utilizada de forma isolada para interpretar solicitações do WhatsApp, edições em lote e perguntas em linguagem natural sem expor dados do banco.",
    200, col3
)

adicionar_tecnologia(
    tecnologias['FastAPI'],
    "Framework utilizado na camada de backend REST (com Pydantic e Uvicorn) que estrutura os serviços e integrações da plataforma.",
    190, col1
)

adicionar_tecnologia(
    tecnologias['SQLite'],
    "Banco de dados relacional local responsável por indexar todo o histórico de 2020 a 2026 com consultas determinísticas rápidas (em arquitetura pronta para PostgreSQL).",
    180, col2
)

adicionar_tecnologia(
    tecnologias['Pandas'],
    "Biblioteca utilizada no processamento dos dados históricos, consolidação de indicadores (em conjunto com Altair) e integração segura com as planilhas Excel.",
    200, col3
)

st.divider()

st.write("""A Central de Gestão representa um dos projetos de maior impacto que já construí: uniu engenharia de software, 
         análise de dados e Inteligência Artificial aplicada com responsabilidade para transformar o dia a dia de um setor 
         inteiro dentro do Ministério Público do Pará.""")
