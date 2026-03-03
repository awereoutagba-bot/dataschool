import streamlit as st

st.set_page_config(page_title="Tarifs · DataSchool", page_icon="💰", layout="wide")

# ================= STYLE =================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background: linear-gradient(135deg,#020617,#0f172a);
    color:#f8fafc;
}

/* TITRE */
.page-title {
    font-family:'Syne';
    font-size:2.5rem;
    font-weight:800;
}
.page-title span {
    background: linear-gradient(90deg,#22c55e,#84cc16);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

/* CARD PRICING */
.card {
    background: rgba(255,255,255,0.05);
    border-radius:18px;
    padding:2rem;
    text-align:center;
    border:1px solid rgba(255,255,255,0.1);
    transition:0.4s;
    height:100%;
}
.card:hover {
    transform: translateY(-10px);
    border:1px solid #22c55e;
    box-shadow:0 20px 40px rgba(0,0,0,0.4);
}

/* FEATURED */
.featured {
    border:2px solid #22c55e;
    background: linear-gradient(180deg,rgba(34,197,94,0.15),rgba(255,255,255,0.05));
}

/* BADGE */
.badge {
    background:#22c55e;
    color:#022c22;
    font-size:.7rem;
    padding:.3rem .8rem;
    border-radius:20px;
    display:inline-block;
    margin-bottom:.8rem;
    font-weight:600;
}

/* PRICE */
.price {
    font-size:2.4rem;
    font-weight:800;
    color:#22c55e;
    margin:.8rem 0;
}

/* LIST */
.list li {
    padding:.4rem 0;
    border-bottom:1px solid rgba(255,255,255,0.08);
    font-size:.9rem;
    color:#cbd5f5;
}

/* BUTTON spacing */
.btn-space {
    margin-top:1rem;
}
</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.markdown('<div class="page-title">Tarifs <span>simples & efficaces</span></div>', unsafe_allow_html=True)

st.markdown("""
<p style="color:#94a3b8;margin-bottom:2rem;max-width:600px;">
Choisissez une offre adaptée à votre établissement. 
Chaque solution est pensée pour vous faire gagner du temps et améliorer vos décisions.
</p>
""", unsafe_allow_html=True)

# ================= DATA =================
plans = [
    {
        "name": "Micro-mission",
        "price": "15 000 F",
        "unit": "mission ponctuelle",
        "featured": False,
        "items": [
            "✔ Correction Excel",
            "✔ Graphique simple",
            "✔ 48–72h",
            "✔ 1 révision"
        ],
        "cta": "Demander un devis",
    },
    {
        "name": "Mission Complète",
        "price": "45 000 F",
        "unit": "par projet",
        "featured": True,
        "items": [
            "✔ Analyse + Dashboard",
            "✔ Automatisation Excel",
            "✔ Rapport PDF",
            "✔ Formation incluse",
            "✔ Support 30 jours"
        ],
        "cta": "🔥 Choisir cette offre",
    },
    {
        "name": "Accompagnement",
        "price": "Sur devis",
        "unit": "mensuel",
        "featured": False,
        "items": [
            "✔ Suivi continu",
            "✔ Dashboard évolutif",
            "✔ Missions web",
            "✔ Priorité"
        ],
        "cta": "Nous contacter",
    },
]

# ================= CARDS =================
cols = st.columns(3, gap="large")

for col, plan in zip(cols, plans):
    with col:

        featured_class = "card featured" if plan["featured"] else "card"
        badge = '<div class="badge">⭐ Le plus choisi</div>' if plan["featured"] else ""

        items_html = "".join(f"<li>{item}</li>" for item in plan["items"])

        st.markdown(f"""
        <div class="{featured_class}">
            {badge}
            <h3 style="font-family:Syne;">{plan["name"]}</h3>
            <div class="price">{plan["price"]}</div>
            <div style="color:#94a3b8;font-size:.85rem;margin-bottom:1.5rem;">{plan["unit"]}</div>
            <ul class="list" style="list-style:none;text-align:left;padding:0;">
                {items_html}
            </ul>
        </div>
        """, unsafe_allow_html=True)

        btn_type = "primary" if plan["featured"] else "secondary"

        st.markdown('<div class="btn-space">', unsafe_allow_html=True)
        if st.button(plan["cta"], use_container_width=True, type=btn_type, key=plan["name"]):
            st.switch_page("pages/4_Contact.py")
        st.markdown('</div>', unsafe_allow_html=True)

# ================= FAQ =================
st.divider()
st.markdown("### ❓ Questions fréquentes")

with st.expander("💳 Paiement"):
    st.write("50% au début, 50% à la livraison (Mobile Money ou virement).")

with st.expander("🔒 Confidentialité"):
    st.write("Vos données restent strictement privées et sécurisées.")

with st.expander("🔄 Modifications"):
    st.write("Oui, ajustements inclus pendant 30 jours + formation fournie.")

with st.expander("🛠️ Outils utilisés"):
    st.write("Python, Streamlit, Excel/VBA, Power BI, Web Apps.")