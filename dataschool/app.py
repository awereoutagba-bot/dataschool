import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="DataSchool · Freelance Data & Dev",
    page_icon="📊",
    layout="wide"
)

# ================== STYLE ==================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background: linear-gradient(135deg, #0f172a, #020617);
    color: #f1f5f9;
}

/* TITRE */
.hero-title {
    font-family:'Syne',sans-serif;
    font-size:3rem;
    font-weight:800;
    line-height:1.1;
    color:#f8fafc;
}
.hero-title span {
    background: linear-gradient(90deg,#22c55e,#84cc16);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

/* BADGE */
.badge {
    background: rgba(34,197,94,0.15);
    color:#22c55e;
    padding:.4rem 1rem;
    border-radius:20px;
    font-size:.8rem;
    display:inline-block;
    margin-bottom:1rem;
}

/* CARTE STATS */
.stat-box {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    border-radius:16px;
    padding:1.5rem;
    text-align:center;
    border:1px solid rgba(255,255,255,0.1);
    transition:0.3s;
}
.stat-box:hover {
    transform: translateY(-5px);
    border:1px solid #22c55e;
}
.num {
    font-size:2.2rem;
    font-weight:800;
    color:#22c55e;
}
.lbl {
    font-size:.85rem;
    color:#94a3b8;
}

/* SERVICES */
.svc {
    background: rgba(255,255,255,0.05);
    border-radius:16px;
    padding:1.3rem;
    transition:0.3s;
}
.svc:hover {
    transform:scale(1.03);
    background: rgba(34,197,94,0.08);
}
.svc h3 {
    font-family:'Syne';
    font-size:1rem;
    margin-top:.5rem;
}

/* PROCESS */
.step {
    border-left:3px solid #22c55e;
    padding-left:1rem;
}
.step h4 {
    font-family:'Syne';
}

/* STRIP CONTACT */
.cstrip {
    background: linear-gradient(90deg,#22c55e,#16a34a);
    padding:1rem;
    border-radius:12px;
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-top:1rem;
    color:white;
}
</style>
""", unsafe_allow_html=True)

# ================== HERO ==================
col1, col2 = st.columns([1.2,1])

with col1:
    st.markdown('<div class="badge">● Disponible · Freelance</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Data & Dev pour les <span>écoles</span></div>', unsafe_allow_html=True)

    st.markdown("""
    <p style="color:#94a3b8;max-width:500px;">
    Je transforme vos données scolaires en décisions intelligentes :
    dashboards, automatisation Excel et applications web.
    </p>
    """, unsafe_allow_html=True)

    if st.button("🚀 Démarrer un projet"):
        st.switch_page("pages/4_Contact.py")

    st.markdown("""
    <div class="cstrip">
        <div>📱 WhatsApp</div>
        <strong>+228 90 50 65 47</strong>
        <div>Réponse rapide ⚡</div>
    </div>
    """, unsafe_allow_html=True)

# ================== STATS ==================
with col2:
    c1, c2 = st.columns(2)
    c1.markdown('<div class="stat-box"><div class="num">87%</div><div class="lbl">Réussite</div></div>', unsafe_allow_html=True)
    c2.markdown('<div class="stat-box"><div class="num">14.3</div><div class="lbl">Moyenne</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="stat-box"><div class="num">2 min</div><div class="lbl">Rapport auto</div></div>', unsafe_allow_html=True)

# ================== MINI DASHBOARD ==================
st.divider()
st.markdown("### 📊 Aperçu des performances")

data = pd.DataFrame({
    "Mois": ["Jan", "Fév", "Mar", "Avr", "Mai"],
    "Réussite": [70, 75, 80, 85, 87]
})

st.line_chart(data.set_index("Mois"))

# ================== SERVICES ==================
st.divider()
st.markdown("### 🛠️ Services")

cols = st.columns(4)
services = [
    ("📊","Analyse","Insights sur notes & élèves"),
    ("📈","Dashboards","Visualisation dynamique"),
    ("⚙️","Automatisation","Excel + VBA"),
    ("🌐","Web Apps","Outils internes"),
]

for col, (icon, title, desc) in zip(cols, services):
    col.markdown(f"""
    <div class="svc">
        <div style="font-size:1.8rem">{icon}</div>
        <h3>{title}</h3>
        <p style="color:#94a3b8;font-size:.85rem">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ================== PROCESS ==================
st.divider()
st.markdown("### ⚡ Processus")

steps = [
    ("01","Discussion","Analyse du besoin"),
    ("02","Devis","Clair et rapide"),
    ("03","Livraison","Avec formation"),
    ("04","Support","30 jours inclus")
]

cols = st.columns(4)
for col, (n,t,d) in zip(cols, steps):
    col.markdown(f"""
    <div class="step">
        <strong>{n}</strong>
        <h4>{t}</h4>
        <p style="color:#94a3b8">{d}</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown('<p style="text-align:center;color:#64748b;">DataSchool · +228 90 50 65 47</p>', unsafe_allow_html=True)