import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Dashboard · DataSchool", page_icon="📊", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebar"] { background: #0d0f0c !important; }
[data-testid="stSidebarNav"] span { color: #f5f2eb !important; }
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&display=swap');
.page-title { font-family:'Syne',sans-serif; font-size:2.2rem; font-weight:800; color:#0d0f0c; }
.page-title span { color:#1a7a4a; }
.metric-card { background:#0d0f0c; color:#f5f2eb; border-radius:12px; padding:1.2rem 1.5rem; }
.metric-card .val { font-family:'Syne',sans-serif; font-size:2rem; font-weight:800; color:#c8e63d; }
.metric-card .lbl { font-size:.8rem; color:#9a9e97; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">Dashboard <span>Scolaire</span> — Démo</div>', unsafe_allow_html=True)
st.caption("Exemple interactif · Vos données réelles seraient connectées ici")

# ── FILTRES ──
col1, col2, col3 = st.columns(3)
with col1:
    classe = st.selectbox("Classe", ["Toutes", "6ème", "5ème", "4ème", "3ème", "2nde", "1ère", "Terminale"])
with col2:
    trimestre = st.selectbox("Trimestre", ["Trimestre 1", "Trimestre 2", "Trimestre 3", "Annuel"])
with col3:
    matiere = st.selectbox("Matière", ["Toutes", "Mathématiques", "Français", "Physique", "Histoire-Géo", "Anglais"])

st.divider()

# ── GÉNÉRATION DONNÉES DÉMO ──
np.random.seed(42)
classes = ["6ème", "5ème", "4ème", "3ème"]
matieres = ["Maths", "Français", "Physique", "Histoire", "Anglais"]

data = []
for c in classes:
    for m in matieres:
        for _ in range(30):
            note = np.clip(np.random.normal(11.5, 3.5), 0, 20)
            data.append({"Classe": c, "Matière": m, "Note": round(note, 2)})

df = pd.DataFrame(data)

# ── KPIs ──
avg = df["Note"].mean()
above10 = (df["Note"] >= 10).mean() * 100
best_class = df.groupby("Classe")["Note"].mean().idxmax()
best_mat = df.groupby("Matière")["Note"].mean().idxmax()

c1, c2, c3, c4 = st.columns(4)
kpis = [
    (f"{avg:.2f}/20", "Moyenne générale"),
    (f"{above10:.1f}%", "Élèves ≥ 10/20"),
    (best_class, "Meilleure classe"),
    (best_mat, "Meilleure matière"),
]
for col, (val, lbl) in zip([c1, c2, c3, c4], kpis):
    with col:
        st.markdown(f'<div class="metric-card"><div class="val">{val}</div><div class="lbl">{lbl}</div></div>', unsafe_allow_html=True)

st.markdown("")

# ── GRAPHIQUES ──
col_a, col_b = st.columns(2)

with col_a:
    avg_by_class = df.groupby("Classe")["Note"].mean().reset_index()
    fig = px.bar(
        avg_by_class, x="Classe", y="Note",
        title="Moyenne par classe",
        color="Note",
        color_continuous_scale=[[0, "#d0cdc4"], [0.5, "#1a7a4a"], [1, "#c8e63d"]],
        text_auto=".1f"
    )
    fig.update_layout(
        plot_bgcolor="#f5f2eb", paper_bgcolor="#f5f2eb",
        font_family="DM Sans", title_font_size=14,
        showlegend=False, coloraxis_showscale=False,
        yaxis=dict(range=[0, 20])
    )
    st.plotly_chart(fig, use_container_width=True)

with col_b:
    avg_by_mat = df.groupby("Matière")["Note"].mean().reset_index()
    fig2 = px.bar(
        avg_by_mat, x="Note", y="Matière",
        title="Moyenne par matière", orientation="h",
        color="Note",
        color_continuous_scale=[[0, "#d0cdc4"], [0.5, "#1a7a4a"], [1, "#c8e63d"]],
        text_auto=".1f"
    )
    fig2.update_layout(
        plot_bgcolor="#f5f2eb", paper_bgcolor="#f5f2eb",
        font_family="DM Sans", title_font_size=14,
        showlegend=False, coloraxis_showscale=False,
        xaxis=dict(range=[0, 20])
    )
    st.plotly_chart(fig2, use_container_width=True)

# Distribution
fig3 = px.histogram(
    df, x="Note", color="Classe",
    nbins=20, barmode="overlay",
    title="Distribution des notes",
    opacity=0.7,
    color_discrete_sequence=["#1a7a4a", "#c8e63d", "#0d0f0c", "#6b7068"]
)
fig3.update_layout(
    plot_bgcolor="#f5f2eb", paper_bgcolor="#f5f2eb",
    font_family="DM Sans", title_font_size=14
)
st.plotly_chart(fig3, use_container_width=True)

st.divider()
st.info("💡 **Ceci est une démo.** Dans votre projet réel, vos données Excel ou CSV seront importées directement dans ce dashboard.")

if st.button("📩 Obtenir ce dashboard pour mon école", type="primary"):
    st.switch_page("pages/4_Contact.py")
