import streamlit as st
from main import barra_navegacao
from utils import tecnologias, adicionar_tecnologia, botao_voltar

st.set_page_config(layout='wide', page_title="Automação do Sistema ATEC")
barra_navegacao()
botao_voltar()

st.title("Automação do Sistema ATEC")

st.write("""Este projeto foi desenvolvido durante o meu estágio no **Centro de Apoio Operacional Técnico (CAOTEC)** 
         do **Ministério Público do Estado do Pará (MPPA)** para automatizar a extração, o preenchimento e a atualização 
         de dados do **Sistema ATEC** diretamente na planilha de controle do setor.""")

st.write("""Antes da automação, alimentar e manter a planilha atualizada era um trabalho inteiramente manual: era 
         preciso acessar o portal do ATEC, pesquisar solicitação por solicitação pelo número de protocolo, abrir os 
         detalhes de cada demanda e copiar manualmente informações como data de entrada, CAO subsidiário, status, 
         solicitante, promotoria, data de distribuição, natureza, assunto, quesitos complementares, números SIMP/SAJ 
         e os técnicos responsáveis. Além disso, acompanhar periodicamente quais solicitações em andamento já haviam 
         sido finalizadas ou arquivadas tomava horas da equipe.""")

st.write("Para eliminar esse gargalo, construí uma aplicação desktop em Python com automação de navegador (Selenium) e múltiplos modos inteligentes de operação:")

st.write("""1. **Preenchimento por Intervalo:** Permite informar um intervalo de protocolos (ex.: `0001/2026` a `0050/2026`). 
         A automação acessa o sistema, coleta todos os campos relevantes, aplica regras de limpeza e padronização 
         (mapeamento de status, natureza, formatação de siglas de CAOs e remoção de caracteres inválidos para Excel) 
         e grava os dados na planilha — atualizando registros já existentes ou inserindo novos automaticamente.""")

st.write("""2. **Busca Contínua (Automática):** Identifica automaticamente o último protocolo preenchido na planilha e 
         inicia a coleta sequencial a partir do próximo número. Conta com um botão de **Parar Busca** que encerra o 
         processamento com segurança e salva tudo o que já foi coletado até aquele instante.""")

st.write("""3. **Atualização Inteligente de Status:** Lê a planilha para filtrar apenas as solicitações que ainda estão 
         em andamento (*Em Análise* ou *Ainda Não Distribuído*) dentro do intervalo escolhido, consulta somente esses 
         protocolos no sistema e atualiza o status na planilha caso tenham evoluído para *Finalizada*, *Arquivada* ou *Indeferida*.""")

st.write("""4. **Reprocessamento de Falhas:** Identifica automaticamente na planilha os registros marcados como 
         *"Solicitação Não Encontrada"* e executa uma nova tentativa direcionada apenas para esses itens, evitando retrabalho.""")

st.write("""5. **Modo Oculto, Logs e Usabilidade:** A interface permite escolher entre acompanhar o navegador ou rodar 
         em **modo oculto (headless)**. Todo o fluxo executa em segundo plano (threading) com barra de progresso, painel 
         de log colorido em tempo real, resumo quantitativo ao final do lote e exportação do histórico em `.txt`.""")

st.write("""Esta aplicação foi desenvolvida por mim como parte da iniciativa **"Aprimoramento por Indicadores e Automação 
         de Processos"** no CAOTEC/MPPA, que também foi destaque no portal oficial do órgão pela modernização das rotinas 
         ligadas ao sistema ATEC.""")

st.link_button(
    "Ler notícia no Portal do MPPA",
    "https://www2.mppa.mp.br/noticias/caotec-apresenta-projeto-para-otimizar-processos-com-indicadores-e-tecnologia-para-maior-eficiencia-institucional.htm",
    icon="📰"
)

st.write("""Por se tratar de um projeto interno desenvolvido para o órgão, o código-fonte está armazenado em um repositório 
         privado no GitHub e não pode ser compartilhado publicamente devido a questões de confidencialidade.""")

st.divider()

st.subheader("Tecnologias Utilizadas")
col1, col2, col3 = st.columns(3)

adicionar_tecnologia(
    tecnologias['Python'],
    "Linguagem principal responsável pela orquestração da automação, expressões regulares para limpeza de dados e execução assíncrona com threading.",
    200, col1
)

adicionar_tecnologia(
    tecnologias['Selenium'],
    "Biblioteca utilizada para automatizar o navegador Chrome (incluindo modo headless), realizar login, pesquisar solicitações e extrair dados do Sistema ATEC.",
    200, col2
)

adicionar_tecnologia(
    tecnologias['Pandas'],
    "Biblioteca usada para ler a planilha de controle, identificar automaticamente o último protocolo registrado e filtrar itens pendentes ou com falha.",
    200, col3
)

adicionar_tecnologia(
    tecnologias['Excel'],
    "Integrado via OpenPyXL para inserir novos registros e atualizar status diretamente na planilha preservando sua estrutura e formatação.",
    150, col1
)

adicionar_tecnologia(
    tecnologias['Tkinter'],
    "Biblioteca utilizada para construir a interface gráfica desktop com seleção de planilha, modos de busca, barra de progresso e painel de logs exportável.",
    150, col2
)

st.divider()

st.write("""Com essa automação, uma tarefa repetitiva que exigia horas de conferência e digitação manual passou a ser 
         concluída de forma automatizada, padronizada e auditável. Integrada ao Gerenciador de Produtividade e Distribuição, 
         a solução ajudou a estruturar uma base de dados confiável para os indicadores gerenciais do setor.""")
