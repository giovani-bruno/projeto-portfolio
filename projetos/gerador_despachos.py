import streamlit as st
from main import barra_navegacao
from utils import tecnologias, adicionar_tecnologia, botao_voltar

st.set_page_config(layout='wide', page_title="Gerador de Despachos")
barra_navegacao()
botao_voltar()

st.title("Gerador de Despachos")

st.write("""Este projeto foi desenvolvido durante o meu estágio no **Centro de Apoio Operacional Técnico (CAOTEC)** 
         do **Ministério Público do Estado do Pará (MPPA)** para automatizar a leitura, classificação, geração em 
         Word/PDF e organização em rede dos despachos administrativos recebidos diariamente via exportação de conversas 
         do WhatsApp.""")

st.write("""Antes da automação, a equipe precisava abrir o histórico exportado manualmente, identificar uma a uma as 
         mensagens referentes a protocolos do **ATEC**, **GEDOC** e **Central de Comunicação**, copiar o conteúdo para 
         um documento modelo no Microsoft Word, salvar o arquivo `.docx`, converter cada documento para `.pdf` e salvar 
         tudo na pasta correta do servidor de rede (organizada por ano, mês, dia e categoria). Além de demorado, o fluxo 
         manual exigia atenção redobrada para não sobrescrever protocolos repetidos ou classificar documentos no diretório errado.""")

st.write("Para otimizar toda essa rotina, criei uma aplicação desktop moderna em Python que automatiza o processo de ponta a ponta:")

st.write("""1. **Entrada Prática com Arrastar e Soltar (.ZIP ou .TXT):** A interface permite selecionar ou arrastar 
         diretamente a pasta compactada `.zip` exportada pelo WhatsApp (ou o arquivo `.txt`). A aplicação extrai 
         automaticamente o `chat.txt` em diretório temporário, limpa os resíduos ao final e oferece a opção de excluir 
         o `.zip` original após a conclusão.""")

st.write("""2. **Classificação Automática e Tratamento de Duplicidades:** Utilizando expressões regulares, o sistema 
         identifica e separa cada despacho nas categorias **ATEC**, **GEDOC** e **Central de Comunicação**, extraindo 
         o número de protocolo e a data correta. Mensagens idênticas recebem um contador automático (`2x`, `3x`), 
         enquanto conteúdos distintos sob o mesmo protocolo são numerados sequencialmente para evitar qualquer perda de informação.""")

st.write("""3. **Pré-visualização e Seleção Antes de Gerar:** Antes de criar qualquer arquivo, uma janela modal exibe 
         todos os despachos detectados com caixas de seleção e contador em tempo real, permitindo que o usuário revise e 
         escolha exatamente o que deseja gerar.""")

st.write("""4. **Geração de `.docx`, Conversão para `.pdf` e Organização na Rede:** Cada despacho é inserido 
         automaticamente no `template.docx` oficial via `python-docx` e convertido em `.pdf` pelo Microsoft Word em 
         segundo plano (via COM/`pywin32`). Os arquivos são salvos automaticamente na hierarquia de pastas do servidor 
         de rede (`Ano / Mês / Dia / Categoria`), acompanhados do backup do `chat.txt` e de um relatório acumulativo de 
         auditoria (`Relatorio_Geracao.txt`) com data, usuário e lista detalhada dos arquivos criados.""")

st.write("""5. **Experiência de Uso e Segurança:** A interface em **CustomTkinter** conta com alternância de tema 
         **Claro/Escuro**, configuração persistente do caminho de rede em `config.json`, **Modo Teste** (ativado por 
         duplo clique no título para gerar arquivos em pasta local sem alterar a rede oficial), barra de progresso, 
         botão de interrupção segura, atalho para abrir a pasta de destino e empacotamento em executável Windows (`.exe`) 
         com o template embutido via **PyInstaller**.""")

st.write("""Este projeto foi inteiramente desenvolvido por mim, desde o mapeamento da rotina administrativa até a 
         implementação, interface gráfica, empacotamento e entrega para uso diário no setor.""")

st.write("""Por se tratar de um projeto interno desenvolvido para o órgão, o código-fonte está armazenado em um repositório 
         privado no GitHub e não pode ser compartilhado publicamente devido a questões de confidencialidade.""")

st.divider()

st.subheader("Tecnologias Utilizadas")
col1, col2, col3 = st.columns(3)

adicionar_tecnologia(
    tecnologias['Python'],
    "Linguagem principal utilizada no parser de conversas com expressões regulares, manipulação de ZIP/arquivos, threading e regras de classificação.",
    200, col1
)

adicionar_tecnologia(
    tecnologias['CustomTkinter'],
    "Framework utilizado para construir a interface gráfica moderna com tema claro/escuro, pré-visualização modal, logs em tempo real e suporte a arrastar e soltar (TkinterDnD2).",
    200, col2
)

adicionar_tecnologia(
    tecnologias['python-docx'],
    "Biblioteca utilizada para carregar o template institucional do Word e gerar automaticamente os documentos `.docx` padronizados.",
    200, col3
)

adicionar_tecnologia(
    tecnologias['pywin32'],
    "Biblioteca utilizada para integrar com o Microsoft Word via automação COM em segundo plano e converter cada despacho para `.pdf` automaticamente.",
    160, col1
)

adicionar_tecnologia(
    tecnologias['PyInstaller'],
    "Ferramenta utilizada para empacotar a aplicação e o template `.docx` em um executável Windows (`.exe`) pronto para uso pela equipe.",
    180, col2
)

st.divider()

st.write("""Com o Gerador de Despachos, a produção e organização diária de dezenas de documentos que antes demandava 
         trabalho manual repetitivo passou a ser concluída em poucos cliques — com padronização visual garantida, 
         rastreabilidade completa via relatórios de geração e zero risco de erros de nomenclatura ou diretório.""")
