import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import streamlit as st

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================
st.set_page_config(
    page_title="Manual do Colaborador - Onboarding",
    page_icon="🚀",
    layout="centered",
)

# ==========================================
# FUNÇÃO PARA ENVIAR E-MAIL AUTOMÁTICO
# ==========================================
def enviar_email_notificacao(nome, email_funcionario, setor):
    """Envia um e-mail de notificação para o ponto focal informando que o onboarding foi concluído."""
    # Configurações do remetente (Pode usar um e-mail do sistema ou da empresa)
    EMAIL_REMETENTE = os.environ.get("EMAIL_REMETENTE", "seu_email_empresa@gmail.com")
    SENHA_REMETENTE = os.environ.get("SENHA_REMETENTE", "sua_senha_de_app_aqui")
    
    # E-mail do Ponto Focal / RH responsável
    EMAIL_PONTO_FOCAL = "pontofocal@suaempresa.com"

    msg = MIMEMultipart()
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = EMAIL_PONTO_FOCAL
    msg["Subject"] = f"🚀 Onboarding Concluído: {nome} ({setor})"

    corpo = f"""
    Olá, Ponto Focal!

    O novo colaborador concluiu com sucesso todas as etapas da trilha de ambientação/onboarding.

    📌 Detalhes do Colaborador:
    - Nome: {nome}
    - E-mail: {email_funcionario}
    - Setor/Área: {setor}
    - Status: Apto para iniciar as atividades!

    ---
    Mensagem enviada automaticamente pelo Sistema de Onboarding.
    """

    msg.attach(MIMEText(corpo, "plain"))

    try:
        # Exemplo utilizando o servidor SMTP do Gmail
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_REMETENTE, SENHA_REMETENTE)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        # Caso falhe o envio por SMTP sem credenciais configuradas, registra o aviso no log
        print(f"Erro ao enviar e-mail: {e}")
        return False


# ==========================================
# INTERFACE DO USUÁRIO (STREAMLIT)
# ==========================================

st.title("🚀 Manual do Colaborador & Ambientação")
st.subheader("Bem-vindo(a) à equipe! Complete as etapas abaixo para finalizar o seu onboarding.")

st.divider()

# --- 1. IDENTIFICAÇÃO DO COLABORADOR ---
st.markdown("### 👤 Suas Informações")
col1, col2 = st.columns(2)

with col1:
    nome = st.text_input("Seu Nome Completo:")
with col2:
    email = st.text_input("Seu E-mail Corporativo:")

setor = st.selectbox(
    "Selecione sua Área/Setor:",
    ["Desenvolvimento de Software", "Recursos Humanos", "Vendas/Comercial", "Financeiro", "Operações"]
)

st.divider()

# --- 2. TRILHA DE ONBOARDING (CHECKLIST) ---
st.markdown("### 📚 Trilha de Ambientação")

if not nome or not email:
    st.info("💡 Preencha o seu **Nome** e **E-mail** acima para desbloquear as etapas.")
else:
    # Controle de estado dos passos
    m1 = st.checkbox("1. Assistir ao Vídeo da Cultura e Valores da Empresa")
    if m1:
        # Exemplo de vídeo incorporado
        st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

    m2 = st.checkbox("2. Ler o Código de Conduta e Ética")
    if m2:
        st.info("📄 [Clique aqui para baixar o PDF do Código de Conduta](https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf)")

    m3 = st.checkbox("3. Entender as Ferramentas de Trabalho (Slack, Jira, GitHub)")
    if m3:
        st.write("Sua equipe utiliza o **Slack** para comunicação diária e o **Jira** para acompanhamento de demandas.")

    m4 = st.checkbox("4. Confirmar Leitura dos Benefícios e Política de Ponto")

    # --- 3. BARRA DE PROGRESSO DINÂMICA ---
    passos_concluidos = sum([m1, m2, m3, m4])
    total_passos = 4
    progresso = passos_concluidos / total_passos

    st.write("")
    st.markdown(f"**Progresso da Trilha:** {int(progresso * 100)}%")
    st.progress(progresso)

    st.divider()

    # --- 4. CONCLUSÃO E DISPARO DE E-MAIL ---
    if passos_concluidos == total_passos:
        st.balloons()  # Efeito visual de comemoração
        st.success("🎉 **Parabéns! Você concluiu todas as etapas da sua ambientação!**")
        
        if st.button("✅ Enviar Notificação de Conclusão ao Ponto Focal"):
            with st.spinner("Enviando confirmação para o seu gestor..."):
                # Tenta enviar o e-mail real
                sucesso = enviar_email_notificacao(nome, email, setor)
                
                if sucesso:
                    st.success("📩 E-mail enviado com sucesso! Seu ponto focal já foi notificado e você está apto a começar.")
                else:
                    # Exibição simplificada caso o servidor SMTP de e-mail ainda não tenha senha configurada
                    st.warning("⚠️ Suas etapas foram marcadas como concluídas no sistema! (Nota: Configure as credenciais de SMTP para o envio de e-mails reais em produção).")