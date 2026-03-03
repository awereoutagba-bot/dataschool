import streamlit as st

st.set_page_config(page_title="Services · DataSchool", page_icon="🛠️", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebar"] { background: #0d0f0c !important; }
[data-testid="stSidebarNav"] span { color: #f5f2eb !important; }
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');
.page-title { font-family:'Syne',sans-serif; font-size:2.5rem; font-weight:800; letter-spacing:-0.02em; color:#0d0f0c; }
.page-title span { color:#1a7a4a; }
.tag { background:#c8e63d; color:#0d0f0c; font-size:.7rem; padding:.2rem .6rem; border-radius:1rem; font-weight:600; }
.scard { background:#edeae2; border:1px solid #d0cdc4; border-radius:14px; padding:2rem; height:100%; }
.scard h3 { font-family:'Syne',sans-serif; font-weight:700; font-size:1.1rem; margin:.6rem 0; }
.scard p { color:#6b7068; font-size:.88rem; line-height:1.65; }
.scard ul { color:#6b7068; font-size:.85rem; padding-left:1.2rem; }
.scard ul li { margin:.3rem 0; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">Mes <span>services</span></div>', unsafe_allow_html=True)
st.markdown("<p style='color:#6b7068;margin-bottom:2rem;'>Des solutions concrètes adaptées aux établissements scolaires.</p>", unsafe_allow_html=True)

services = [
    {
        "icon": "📊",
        "title": "Analyse de données scolaires",
        "tag": "Data Analysis",
        "desc": "Je traite et analyse vos données brutes (notes, effectifs, absentéisme, résultats aux examens) pour en extraire des tendances claires et des recommandations concrètes.",
        "items": ["Nettoyage et structuration des données", "Statistiques descriptives par classe/matière", "Identification des élèves en difficulté", "Rapports PDF ou Excel livrés"],
    },
    {
        "icon": "🖥️",
        "title": "Dashboards interactifs",
        "tag": "Dashboard",
        "desc": "Des tableaux de bord dynamiques pour piloter votre établissement. Filtres par classe, trimestre, matière. Visualisations claires et exportables.",
        "items": ["Suivi des moyennes et progressions", "Taux de réussite par matière", "Graphiques de distribution", "Export PDF / impression"],
    },
    {
        "icon": "⚙️",
        "title": "Automatisation Excel",
        "tag": "Excel / VBA",
        "desc": "Fini la saisie répétitive. Je crée des fichiers Excel intelligents avec macros VBA pour automatiser vos tâches chronophages.",
        "items": ["Génération automatique de bulletins", "Calcul de moyennes pondérées", "Rapports de fin de trimestre en 1 clic", "Formulaires de saisie simplifiés"],
    },
    {
        "icon": "🌐",
        "title": "Petites missions web",
        "tag": "Web Dev",
        "desc": "Des solutions web légères et fonctionnelles pour votre école. Site vitrine, formulaire d'inscription, mini-application interne.",
        "items": ["Site vitrine moderne et responsive", "Formulaire d'inscription en ligne", "Mini-app de gestion interne", "Hébergement et mise en ligne guidés"],
    },
]

col1, col2 = st.columns(2, gap="large")
for i, s in enumerate(services):
    with (col1 if i % 2 == 0 else col2):
        items_html = "".join(f"<li>{item}</li>" for item in s["items"])
        st.markdown(f"""
        <div class="scard">
            <div style="font-size:2rem">{s["icon"]}</div>
            <h3>{s["title"]}</h3>
            <span class="tag">{s["tag"]}</span>
            <p style="margin-top:.8rem">{s["desc"]}</p>
            <ul style="margin-top:.8rem">{items_html}</ul>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("")

st.divider()
if st.button("📩 Demander un devis gratuit", type="primary"):
    st.switch_page("pages/4_Contact.py")
