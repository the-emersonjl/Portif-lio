import streamlit as st
import pandas as pd
import numpy as np
import base64
from PIL import Image
import os

# ==========================================
# 🏗️ ARQUITETURA E COMENTÁRIOS DO SISTEMA
# ==========================================
# Este projeto foi desenvolvido utilizando Streamlit, um framework de Python voltado 
# para a criação de aplicações web de dados de forma rápida e eficiente.
# A estrutura segue os princípios de Single Page Application (SPA).

# 1. Customização Visual (CSS): 
#    - Injetamos CSS customizado para garantir uma estética 'Urban Tech' inspirada em SP.
#    - Cores primárias: Azul Industrial (#007BFF) e Cinza Grafite (#0F1115).
# 2. Gerenciamento de Assets: 
#    - As imagens, PDFs e vídeos são carregados localmente da pasta 'assets/'.
# 3. Interatividade: 
#    - Uso de componentes nativos do Streamlit como colunas, buffers de download e expanders.

# --- CONFIGURAÇÃO INICIAL DA PÁGINA ---
st.set_page_config(
    page_title="Emerson Lima - Portfólio de Dados & Full-Stack",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- SISTEMA DE DESIGN (CSS CUSTOMIZADO) ---
def apply_custom_styles():
    """Aplica o sistema de design visual via injeção de CSS no HTML do Streamlit."""
    st.markdown("""
    <style>
    /* Importação de Fontes Inter (Corpo) e Plus Jakarta Sans (Títulos) */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&family=Plus+Jakarta+Sans:wght@700;800&display=swap');

    /* Definição de Variáveis de Cores (Design Tokens) */
    :root {
        --bg-color: #0F1115;
        --sidebar-color: #08090B;
        --accent-blue: #007BFF;
        --deep-blue: #0056B3;
        --text-color: #E1E1E1;
        --card-bg: #16191E;
        --border-color: #24272E;
    }

    /* Estilização Geral da Aplicação */
    .stApp {
        background-color: var(--bg-color);
        color: var(--text-color);
        font-family: 'Inter', sans-serif;
    }

    /* Tipografia de Títulos */
    h1, h2, h3 {
        font-family: 'Plus Jakarta Sans', sans-serif;
        text-transform: uppercase;
        letter-spacing: -0.01em;
        font-weight: 800;
    }

    h1 { color: #FFFFFF !important; font-size: 3rem !important; }
    h2 { border-left: 6px solid var(--accent-blue); padding-left: 15px; color: #FFFFFF !important; }

    /* Estilização da Sidebar (Barra Lateral) */
    [data-testid="stSidebar"] {
        background-color: var(--sidebar-color);
        border-right: 1px solid var(--border-color);
    }

    /* Container da Foto de Perfil com Efeitos de Glow */
    .profile-container {
        display: flex;
        justify-content: center;
        margin-bottom: 20px;
    }
    .profile-photo {
        border-radius: 50%;
        border: 4px solid var(--accent-blue);
        box-shadow: 0 0 25px rgba(0, 123, 255, 0.4);
        transition: transform 0.3s;
    }
    .profile-photo:hover {
        transform: scale(1.05);
    }

    /* Estilização dos Projetos (Cartões Interativos) */
    .project-card {
        background-color: var(--card-bg);
        border: 1px solid var(--border-color);
        padding: 30px;
        border-radius: 4px;
        transition: all 0.4s ease;
        position: relative;
        margin-bottom: 20px;
        height: 100%;
    }
    .project-card:hover {
        border-color: var(--accent-blue);
        transform: translateY(-8px);
        box-shadow: 0 10px 40px rgba(0, 123, 255, 0.15);
    }
    .project-card::before {
        content: "";
        position: absolute;
        top:0; left:0; width:4px; height:100%;
        background: var(--accent-blue);
    }

    /* Etiquetas de Tecnologias (Tech Badges) */
    .tech-badge {
        display: inline-block;
        font-size: 0.7rem;
        padding: 4px 12px;
        background: rgba(0, 123, 255, 0.1);
        border: 1px solid var(--accent-blue);
        color: var(--accent-blue);
        margin: 4px;
        font-weight: 700;
        text-transform: uppercase;
    }

    /* Botões Padrão do Streamlit Customizados */
    .stButton>button {
        background-color: var(--accent-blue) !important;
        color: white !important;
        border: none !important;
        border-radius: 4px !important;
        padding: 12px 24px !important;
        font-weight: 700 !important;
        width: 100%;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: var(--deep-blue) !important;
        box-shadow: 0 0 20px rgba(0, 123, 255, 0.5);
    }

    /* Links de Redes Sociais com Efeito Hover Centralizado */
    .social-link {
        display: flex;
        align-items: center;
        justify-content: center;
        text-decoration: none;
        color: var(--text-color);
        padding: 12px;
        border: 1px solid var(--border-color);
        margin-bottom: 12px;
        transition: 0.3s;
        border-radius: 4px;
        gap: 10px;
    }
    .social-link:hover {
        background: var(--accent-blue);
        color: white !important;
        border-color: var(--accent-blue);
    }

    /* Esconde elementos nativos desnecessários do Streamlit para um Clean Look */
    header, footer { visibility: hidden; }
    </style>
    """, unsafe_allow_html=True)

# Aplica os estilos no início da execução
apply_custom_styles()

# --- FUNÇÕES DE INTERFACE ---
def get_pdf_download_link(path, text):
    """
    Lê um arquivo PDF localmente, converte para Base64 e gera um link de download HTML.
    Isso permite que o recrutador baixe o currículo diretamente sem sair da aplicação.
    """
    try:
        with open(path, "rb") as f:
            pdf_data = f.read()
        b64 = base64.b64encode(pdf_data).decode()
        return f'<a href="data:application/octet-stream;base64,{b64}" download="{os.path.basename(path)}" style="text-decoration:none; display: block; text-align: center; background: #007BFF; color: white; padding: 14px; margin-top: 15px; font-weight: bold; border-radius: 4px; box-shadow: 0 5px 15px rgba(0, 123, 255, 0.3);">{text}</a>'
    except Exception as e:
        return None

# --- CONSTRUÇÃO DO CONTEÚDO ---

# ==========================================
# 1. SIDEBAR (Identidade e Conexões)
# ==========================================
with st.sidebar:
    # Container para a Foto de Perfil (Lógica de detecção de extensões comuns)
    st.markdown('<div class="profile-container">', unsafe_allow_html=True)
    foto_path = "assets/perfil.jpg.jpeg" if os.path.exists("assets/perfil.jpg.jpeg") else "assets/perfil.jpg"
    try:
        foto = Image.open(foto_path)
        st.image(foto, use_container_width=True)
    except:
        st.info("💡 Salve sua foto como 'assets/perfil.jpg' para exibi-la aqui.")
    st.markdown('</div>', unsafe_allow_html=True)

    # Identificação Principal
    st.markdown('<h2 style="border-left:none; padding-left:0; color: #007BFF !important; text-align: center;">EMERSON LIMA</h2>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #888;">Analista de Dados & Desenvolvedor de Sistemas</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🔌 CONTATOS")
    # Links Sociais integrados com Ícones SVG externos para alta compatibilidade
    st.markdown(f"""
    <a href="mailto:the.emersonjl@gmail.com" class="social-link">
        <img src="https://www.gstatic.com/images/branding/product/2x/gmail_48dp.png" width="20"> Gmail
    </a>
    <a href="https://www.linkedin.com/in/emerson-lima-a9b048387/" target="_blank" class="social-link">
        <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="20"> LinkedIn
    </a>
    <a href="https://github.com/the-emersonjl" target="_blank" class="social-link">
        <img src="https://cdn-icons-png.flaticon.com/512/25/25231.png" width="20" style="filter: invert(1);"> GitHub
    </a>
    <a href="https://medium.com/@the.emersonjl" target="_blank" class="social-link">
        <img src="https://cdn-icons-png.flaticon.com/512/2111/2111505.png" width="20" style="filter: invert(1);"> Medium
    </a>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 👨‍💻 TECNOLOGIAS")
    # Tags Dinâmicas da Stack Tecnológica
    stack = ["Estatística","IA & Agentes", "VibeCoding", "SQL / Python", "Power BI", "Excel", "ETL Pipelines"]
    for s in stack:
        st.markdown(f'<span class="tech-badge">{s}</span>', unsafe_allow_html=True)

# ==========================================
# 2. SEÇÃO HERO (Proposta de Valor)
# ==========================================
st.markdown("# SOBRE")
st.markdown("""
Atuo como Analista de Dados com foco na transformação de grandes volumes de dados em insights acionáveis e estratégicos para o negócio.
Possuo domínio no ciclo completo de Data Analytics, desde a extração e tratamento de dados através de processos de ETL até a visualização avançada.
""")

# Lógica de Gatilho de Download do Currículo
if st.button("📄 BAIXAR CURRÍCULO PROFISSIONAL"):
    # Tenta localizar o PDF na pasta assets
    download_btn = get_pdf_download_link("assets/EMERSON_ANALISTA.pdf", "CLIQUE PARA SALVAR O PDF")
    if download_btn:
        st.markdown(download_btn, unsafe_allow_html=True)
    else:
        st.error("Arquivo 'assets/EMERSON_ANALISTA.pdf' não localizado.")

st.markdown("---")

# ==========================================
# 3. ÁREA DE IMPACTO (Analytics)
# ==========================================
st.markdown("## 📊 PROJETOS DE ANALYTICS")
# Grade de 2 colunas para exibição dos cases do Medium
a1, a2 = st.columns(2)

with a1:
    st.markdown("""
    <div class="project-card">
        <h3>OTIMIZAÇÃO DE ENTREGAS</h3>
        <p><b>Data Analytics & Produtividade</b></p>
        <span class="tech-badge">Python</span>
        <span class="tech-badge">Excel</span>
        <span class="tech-badge">Analise de Dados</span>
        <p>Projeto focado na otimização de produtividade no setor de entregas, utilizando análise de dados para identificar gargalos operacionais.</p>
        <a href="https://medium.com/@the.emersonjl/projeto-de-otimiza%C3%A7%C3%A3o-de-produtividade-no-setor-de-entregas-42fe0f3eb2d3" target="_blank" style="text-decoration:none; display: block; text-align: center; background: #007BFF; color: white; padding: 12px; margin-top: 15px; font-weight: bold; border-radius: 4px;">📖 LER NO MEDIUM</a>
    </div>
    """, unsafe_allow_html=True)

with a2:
    st.markdown("""
    <div class="project-card">
        <h3>MARKETING ANALYTICS</h3>
        <p><b>Perfil de Cliente & Propensão</b></p>
        <span class="tech-badge">Excel</span>
        <span class="tech-badge">Estatística</span>
        <span class="tech-badge">Analise de Dados</span>
        <p>Estudo de caso focado na identificação do perfil de cliente propenso à compra, utilizando técnicas avançadas de análise estatística.</p>
        <a href="https://medium.com/@the.emersonjl/estudo-de-caso-marketing-analytics-identifica%C3%A7%C3%A3o-do-perfil-de-cliente-propenso-%C3%A0-compra-fe5b43021451" target="_blank" style="text-decoration:none; display: block; text-align: center; background: #007BFF; color: white; padding: 12px; margin-top: 15px; font-weight: bold; border-radius: 4px;">📖 LER NO MEDIUM</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# 4. ÁREA DE ENGENHARIA (Sistemas)
# ==========================================
st.markdown("## ⚙️ PROGRAMAS DESENVOLVIDOS")
p1, p2 = st.columns(2)

with p1:
    # Caso MotoInvest: Foco em Agente de IA e Mobile
    st.markdown("""
    <div class="project-card">
        <h3>MOTOINVEST</h3>
        <p><b>Gestão Financeira para Profissionais Autônomos</b></p>
        <span class="tech-badge">React & TypeScript</span>
        <span class="tech-badge">Mobile Support</span>
        <span class="tech-badge">Agente de IA</span>
        <p>Gestor financeiro de ia para auxiliar motociclistas a retomar a vida financeira para atingir seus objetivos.</p>
        <a href="https://github.com/the-emersonjl/MotoInvest" target="_blank" style="text-decoration:none; display: block; text-align: center; background: #007BFF; color: white; padding: 12px; margin-top: 15px; font-weight: bold; border-radius: 4px;">📂 VER REPOSITÓRIO</a>
    </div>
    """, unsafe_allow_html=True)
    # Expander de Vídeo para Demonstração Local Redimensionada
    with st.expander("▶️ VER DEMONSTRAÇÃO"):
        v_col1, v_col2, v_col3 = st.columns([1, 2, 1]) # Centraliza o vídeo reduzindo o tamanho
        with v_col2:
            st.video("assets/video_motoinvest.mp4")

with p2:
    # Caso Receipt-Extractor: Foco em Visão Computacional
    st.markdown("""
    <div class="project-card">
        <h3>RECEIPT-EXTRACTOR</h3>
        <p><b>Automação Industrial via OCR e Visão Computacional</b></p>
        <span class="tech-badge">OpenCV</span>
        <span class="tech-badge">Python</span>
        <span class="tech-badge">Automação</span>
        <span class="tech-badge">IA Vision</span>
        <p>Sistema que automatiza a captura de dados em campo, processando imagens de documentos e convertendo em tabelas estruturadas com IA.</p>
        <a href="https://github.com/the-emersonjl/Receipt-Extractor" target="_blank" style="text-decoration:none; display: block; text-align: center; background: #007BFF; color: white; padding: 12px; margin-top: 15px; font-weight: bold; border-radius: 4px;">📂 VER REPOSITÓRIO</a>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# 5. RODAPÉ (Assinatura e Localização)
# ==========================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; border-top: 1px solid #24272E; padding: 40px; color: #555;">
    <p>EMERSON LIMA | 2026 | CONSTRUÍDO COM PYTHON & STREAMLIT</p>
    <p style="font-size: 0.7rem; letter-spacing: 2px;">SÃO PAULO - BRASIL</p>
</div>
""", unsafe_allow_html=True)
