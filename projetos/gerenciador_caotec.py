import streamlit as st
from main import barra_navegacao
from utils import tecnologias, adicionar_tecnologia, botao_voltar

st.set_page_config(layout='wide', page_title="Gerenciador de Produtividade e Distribuição")
barra_navegacao()
botao_voltar()

st.title("Gerenciador de Produtividade e Distribuição")

st.write("""Este projeto foi desenvolvido durante o meu estágio no **Centro de Apoio Operacional Técnico (CAOTEC)** 
         do **Ministério Público do Estado do Pará (MPPA)** com o objetivo de automatizar e unificar o controle mensal 
         e anual de planilhas de produtividade e distribuição de demandas do corpo técnico do setor. A solução 
         substituiu um processo totalmente manual e repetitivo por uma aplicação desktop rápida, segura e intuitiva.""")

st.write("""Antes da criação dessa ferramenta, o fechamento mensal exigia abrir planilhas extensas, filtrar 
         registros por data, contar manualmente quantas análises técnicas e distribuições cada profissional havia 
         realizado em múltiplas colunas e transferir esses números para abas consolidadas. Além de consumir bastante 
         tempo, o processo era altamente suscetível a erros humanos — especialmente por conta de variações na escrita 
         dos nomes dos técnicos (abreviações, acentuação ou diferenças entre maiúsculas e minúsculas).""")

st.write("Para resolver esse cenário de ponta a ponta, desenvolvi uma aplicação desktop unificada com duas abas principais e recursos voltados à confiabilidade dos dados:")

st.write("""1. **Aba de Produtividade:** Permite selecionar a planilha de análises técnicas e escolher um mês específico 
         ou o **Ano Inteiro**. A aplicação contabiliza automaticamente quantas análises cada técnico realizou em todas 
         as colunas de responsáveis e atualiza a aba consolidada célula a célula, preservando integralmente a formatação 
         original da planilha Excel.""")

st.write("""2. **Aba de Distribuição e Análise de Especialidades:** Automatiza a contagem de demandas distribuídas por 
         técnico no período selecionado, mantendo a formatação da aba de destino. Também conta com uma funcionalidade 
         dedicada para **Análise de Especialidades**, que limpa e padroniza os textos (removendo acentos, espaços extras 
         e variações de caixa) para gerar um ranking das especialidades mais demandadas no mês ou no ano.""")

st.write("""3. **Correspondência Inteligente de Nomes e Validações:** Implementei uma lógica de associação flexível entre 
         nomes abreviados e nomes completos (ignorando acentos, ordem das palavras e maiúsculas/minúsculas, priorizando 
         sempre a correspondência mais específica para evitar ambiguidades). Antes de salvar, o sistema verifica se a 
         planilha está aberta em outro programa, alerta sobre eventuais inconsistências de nomes entre as abas e identifica 
         técnicos sem registros de atividade ao longo do ano.""")

st.write("""4. **Relatórios em PDF, Logs e Distribuição em Executável:** Todo o processamento roda em segundo plano com 
         barra de progresso e um painel de log colorido em tempo real (com opção de limpar e exportar o histórico em `.txt`). 
         Ao final de cada análise, o usuário pode gerar relatórios resumidos em PDF prontos para compartilhamento. Além disso, 
         o projeto foi empacotado como um executável Windows (`.exe`) com PyInstaller, permitindo que qualquer pessoa da equipe 
         utilize a ferramenta sem precisar instalar Python ou bibliotecas.""")

st.write("""Esta aplicação foi desenvolvida por mim como parte da iniciativa **"Aprimoramento por Indicadores e Automação 
         de Processos"** no CAOTEC/MPPA, conduzida em conjunto com minha colega de estágio Nycolle Karina da Conceição Pinheiro.""")

st.write("""Por se tratar de um projeto interno desenvolvido para o órgão, o código-fonte está armazenado em um repositório 
         privado no GitHub e não pode ser compartilhado publicamente devido a questões de confidencialidade.""")

st.divider()

st.subheader("📰 Destaque no Portal do MPPA")
st.write("""Em março de 2026, o projeto **"Aprimoramento por Indicadores e Automação de Processos"** — do qual esta 
         ferramenta faz parte — foi apresentado em uma reunião institucional de alinhamento entre a coordenação do 
         **CAOTEC**, a diretoria do **Departamento de Tecnologia da Informação (DTI)**, o **Comitê de Governança da 
         Inovação e da Inteligência Artificial** e a **Divisão de Análise e Programação** do MPPA.""")

st.write("""A iniciativa foi destacada no portal oficial do Ministério Público do Pará pelo protagonismo na proposição 
         de soluções tecnológicas voltadas à eficiência, celeridade e padronização das rotinas internas, resultando no 
         encaminhamento de uma atuação conjunta entre o CAOTEC e o DTI para o aprimoramento contínuo do sistema ATEC.""")

st.link_button(
    "Ler notícia completa no Portal do MPPA",
    "https://www2.mppa.mp.br/noticias/caotec-apresenta-projeto-para-otimizar-processos-com-indicadores-e-tecnologia-para-maior-eficiencia-institucional.htm",
    icon="📰"
)

st.divider()

st.subheader("Tecnologias Utilizadas")
col1, col2, col3 = st.columns(3)

adicionar_tecnologia(
    tecnologias['Python'],
    "Linguagem principal utilizada na lógica de automação, validações, processamento assíncrono (threading) e empacotamento em executável via PyInstaller.",
    200, col1
)

adicionar_tecnologia(
    tecnologias['Pandas'],
    "Biblioteca usada para leitura, filtragem por período, limpeza/padronização de textos e cálculo das métricas de produtividade, distribuição e especialidades.",
    200, col2
)

adicionar_tecnologia(
    tecnologias['Excel'],
    "Integrado via OpenPyXL para atualizar as planilhas de controle célula a célula, garantindo a preservação completa de estilos, fórmulas e formatação original.",
    150, col3
)

adicionar_tecnologia(
    tecnologias['Tkinter'],
    "Biblioteca utilizada para construir a interface gráfica desktop com abas, seleção de arquivos, barra de progresso e painel de logs coloridos.",
    150, col1
)

adicionar_tecnologia(
    tecnologias['ReportLab'],
    "Biblioteca utilizada para gerar relatórios mensais e anuais estilizados em formato PDF a partir dos resultados consolidados.",
    200, col2
)

st.divider()

st.write("""Essa ferramenta transformou uma rotina manual demorada em uma tarefa executada em poucos segundos, trazendo 
         padronização, rastreabilidade e muito mais segurança nos indicadores do setor. É um exemplo prático de como a 
         automação com Python e o cuidado com a experiência do usuário geram impacto real no dia a dia de equipes técnicas.""")
