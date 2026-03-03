import streamlit as st

st.set_page_config(page_title="Contact · DataSchool", page_icon="📩", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&display=swap');
[data-testid="stSidebar"] { background: #0d0f0c !important; }
[data-testid="stSidebarNav"] span { color: #f5f2eb !important; }
.page-title { font-family:'Syne',sans-serif; font-size:2.2rem; font-weight:800; color:#0d0f0c; }
.page-title span { color:#1a7a4a; }
.ibox { background:#edeae2; border:1.5px solid #d0cdc4; border-radius:12px; padding:1rem 1.4rem; margin-bottom:.8rem; }
.ibox strong { color:#0d0f0c; display:block; margin-bottom:.2rem; }
.ibox span { color:#6b7068; font-size:.9rem; }
.wa-btn { display:block; background:#25D366; color:#fff !important; text-align:center; padding:.9rem; border-radius:10px; font-family:'Syne',sans-serif; font-weight:700; font-size:1rem; text-decoration:none; margin-top:.5rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title" style="text-align:center;">Parlons de votre <span>projet</span></div>', unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#6b7068;margin-bottom:2rem;'>Devis gratuit · Réponse sous 24h</p>", unsafe_allow_html=True)

col_form, col_info = st.columns([1.4, 1], gap="large")

with col_form:
    with st.form("contact_form", clear_on_submit=True):
        st.markdown("#### ✉️ Votre message")
        nom = st.text_input("Nom / Établissement *")
        email = st.text_input("Email *")
        mission = st.selectbox("Type de mission", [
            "Analyse de données scolaires",
            "Dashboard interactif",
            "Automatisation Excel",
            "Site / outil web",
            "Mission complète",
            "Autre",
        ])
        budget = st.select_slider("Budget estimé (F CFA)", options=[
            "< 15 000", "15 000 – 30 000", "30 000 – 60 000", "60 000 – 100 000", "> 100 000", "À définir"
        ], value="À définir")
        message = st.text_area("Décrivez votre besoin *", height=140,
            placeholder="Ex: J'ai les notes de 200 élèves dans un Excel et je voudrais un rapport automatique par trimestre...")
        submitted = st.form_submit_button("Envoyer le message 🚀", use_container_width=True, type="primary")

        if submitted:
            if not nom or not email or not message:
                st.error("Merci de remplir les champs obligatoires (*)")
            else:
                st.success(f"✅ Message reçu, **{nom}** ! Je vous réponds sous 24h à **{email}**.")
                st.balloons()

with col_info:
    st.markdown("#### 📬 Coordonnées")
    st.markdown("""
    <div class="ibox"><strong>📱 WhatsApp / Téléphone</strong><span>+228 90 50 65 47</span></div>
    <div class="ibox"><strong>🕐 Disponibilité</strong><span>Lundi – Samedi · 8h – 20h</span></div>
    <div class="ibox"><strong>⚡ Délai de réponse</strong><span>Moins de 24h garanties</span></div>
    <div class="ibox"><strong>💡 Devis</strong><span>Gratuit, sans engagement</span></div>
    """, unsafe_allow_html=True)

    st.markdown("")
    wa_num = "22890506547"
    wa_msg = "Bonjour%2C+je+souhaite+discuter+d%27un+projet+DataSchool."
    st.markdown(f'<a class="wa-btn" href="https://wa.me/{wa_num}?text={wa_msg}" target="_blank">💬 Ouvrir WhatsApp</a>', unsafe_allow_html=True)

    st.markdown("")
    st.info("💡 Vous pouvez aussi m'appeler directement au **+228 90 50 65 47**")
