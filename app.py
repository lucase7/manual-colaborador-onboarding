import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import streamlit as st

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================
st.set_page_config(
    page_title="Manual do Colaborador | Grupo Projeta",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# ESTILIZAÇÃO CUSTOMIZADA (CSS) - GRUPO PROJETA
# ==========================================
st.markdown("""
<style>
    /* Estilização Geral da Página */
    .stApp {
        background-color: #f8f9fa;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Header Superior Estilo Grupo Projeta */
    .header-bar {
        background-color: #0d0d0d;
        color: white;
        padding: 20px 30px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 25px;
        border-bottom: 4px solid #c8102e;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.15);
    }
    
    .header-title {
        font-size: 26px;
        font-weight: 700;
        letter-spacing: 1px;
        margin: 0;
        color: #ffffff;
    }

    .header-subtitle {
        color: #b0b0b0;
        font-size: 14px;
        margin-top: 4px;
    }

    .brand-accent {
        color: #c8102e;
        font-weight: 800;
    }

    /* Cards Personalizados */
    .custom-card {
        background-color: #ffffff;
        padding: 22px;
        border-radius: 10px;
        border: 1px solid #e1e4e8;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.04);
        margin-bottom: 20px;
    }

    /* Destaque das Etapas */
    .step-header {
        color: #111111;
        font-size: 18px;
        font-weight: 600;
        border-left: 4px solid #c8102e;
        padding-left: 10px;
        margin-bottom: 15px;
    }

    /* Botão Primário Estilizado */
    .stButton>button {
        background-color: #c8102e;
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 6px;
        padding: 10px 24px;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #9e0c23;
        color: white;
        box-shadow: 0 4px 10px rgba(200, 16, 46, 0.3);
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNÇÃO PARA ENVIAR E-MAIL AUTOMÁTICO
# ==========================================
def enviar_email_notificacao(nome, email_funcionario, setor):
    """Envia um e-mail de notificação para o ponto focal informando que o onboarding foi concluído."""
    EMAIL_REMETENTE = os.environ.get("EMAIL_REMETENTE", "seu_email_empresa@gmail.com")
    SENHA_REMETENTE = os.environ.get("SENHA_REMETENTE", "sua_senha_de_app_aqui")
    EMAIL_PONTO_FOCAL = "pontofocal@grupoprojeta.com.br"

    msg = MIMEMultipart()
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = EMAIL_PONTO_FOCAL
    msg["Subject"] = f"🚀 Onboarding Concluído: {nome} ({setor}) - Grupo Projeta"

    corpo = f"""
    Olá, Ponto Focal!

    O novo colaborador concluiu com sucesso todas as etapas da trilha de ambientação do Grupo Projeta.

    📌 Detalhes do Colaborador:
    - Nome: {nome}
    - E-mail: {email_funcionario}
    - Setor/Área: {setor}
    - Status: Apto para iniciar as atividades!

    ---
    Mensagem enviada automaticamente pelo Sistema de Ambientação do Grupo Projeta.
    """

    msg.attach(MIMEText(corpo, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_REMETENTE, SENHA_REMETENTE)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")
        return False


# ==========================================
# HEADER DA APLICAÇÃO
# ==========================================
st.markdown("""
<div class="header-bar">
    <div>
        <div class="header-title">GRUPO <span class="brand-accent">PROJETA</span></div>
        <div class="header-subtitle">Portal de Ambientação e Onboarding do Colaborador</div>
    </div>
    <div style="text-align: right;">
        <span style="background-color: #222; padding: 6px 12px; border-radius: 20px; font-size: 12px; border: 1px solid #444;">Há mais de 15 anos oferecendo as melhores soluções</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# LAYOUT EM COLUNAS (PAINEL PRINCIPAL & SIDEBAR)
# ==========================================

col_main, col_side = st.columns([2.2, 1])

with col_side:
    st.markdown('<div class="step-header">👤 Seu Perfil</div>', unsafe_allow_html=True)
    with st.container():
        nome = st.text_input("Nome Completo:")
        email = st.text_input("E-mail Corporativo:")
        setor = st.selectbox(
            "Área / Setor:",
            ["Engenharia & Projetos", "BIM & Tecnologia", "Recursos Humanos", "Comercial / Vendas", "Financeiro & Operações"]
        )

    st.markdown("---")
    st.markdown('<div class="step-header">📌 Ponto Focal Responsável</div>', unsafe_allow_html=True)
    st.info("""
    **Suporte ao Onboarding:**
    * **Ponto Focal:** Gestão de Pessoas / RH
    * **E-mail:** pontofocal@grupoprojeta.com.br
    * **Dúvidas técnicas:** Contate seu lider direto.
    """)

with col_main:
    st.markdown('<div class="step-header">📚 Trilha de Ambientação e Conteúdos</div>', unsafe_allow_html=True)
    
    if not nome or not email:
        st.warning("👈 Preencha seu **Nome** e **E-mail** no painel ao lado para liberar os conteúdos e registrar o seu progresso.")
    else:
        # --- MÓDULO 1 ---
        with st.expander("🎥 Módulo 1: Conhecendo o Grupo Projeta e Nossos Valores", expanded=True):
            st.write("Assista ao vídeo institucional para entender nossa história de excelência em Engenharia e Soluções BIM.")
            m1 = st.checkbox("Marcar Módulo 1 como concluído")
            if m1:
                st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

        # --- MÓDULO 2 ---
        with st.expander("📄 Módulo 2: Código de Conduta, Ética e Segurança", expanded=False):
            st.write("Consulte os manuais oficiais da empresa para conhecer nossas diretrizes operacionais.")
            st.markdown("🔗 [Clique para visualizar o Manual do Colaborador (PDF)](https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf)")
            m2 = st.checkbox("Confirmo que li e estou de acordo com o Código de Conduta")

        # --- MÓDULO 3 ---
        with st.expander("💻 Módulo 3: Ferramentas, Metodologias e Sistemas", expanded=False):
            st.write("Apresentação das plataformas de gestão de projetos, engenharia e comunicação interna.")
            m3 = st.checkbox("Entendi a rotina de trabalho e os softwares utilizados")

        # --- MÓDULO 4 ---
        with st.expander("📋 Módulo 4: Política de Benefícios e Ponto Eletrônico", expanded=False):
            st.write("Informações sobre horários, registro de ponto e benefícios corporativos.")
            m4 = st.checkbox("Confirmo o entendimento sobre os benefícios e a política de ponto")

        # --- PROGRESSO ---
        passos = [m1, m2, m3, m4]
        concluidos = sum(passos)
        total = len(passos)
        progresso = concluidos / total

        st.markdown("---")
        st.markdown(f"**Progresso da Trilha:** `{concluidos}/{total}` etapas concluídas ({int(progresso * 100)}%)")
        st.progress(progresso)

        # --- FINALIZAÇÃO ---
        if concluidos == total:
            st.balloons()
            st.success("🎉 **Parabéns! Você concluiu 100% da trilha de ambientação do Grupo Projeta!**")
            
            if st.button("✅ Confirmar Conclusão e Notificar Ponto Focal"):
                with st.spinner("Enviando notificação para o Ponto Focal..."):
                    sucesso = enviar_email_notificacao(nome, email, setor)
                    if sucesso:
                        st.success("📩 E-mail enviado com sucesso! O ponto focal já foi notificado e você está apto para atuar.")
                    else:
                        st.info("✅ Sua conclusão foi registrada com sucesso! (Aviso: configure as credenciais de SMTP para envio de e-mails em produção).")