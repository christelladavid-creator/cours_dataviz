import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Musées de France", page_icon="🏛️", layout="wide")

PETROLE, CORAIL, SAFRAN, LILAS, PISTACHE = "#153F42", "#E47768", "#F1B94E", "#A997D5", "#A9C69B"
HAUTEUR = 260  # même hauteur pour tous les graphiques (règle 22)

# ---------- STYLE (CSS) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&family=Playfair+Display:wght@600;700&display=swap');
.stApp {background:#F5F0EA; font-family:'DM Sans',sans-serif; color:#153F42;}
header, footer {visibility:hidden;}
.block-container {padding-top:1rem; padding-bottom:0.5rem; max-width:1800px;}
[data-testid="stVerticalBlock"] {gap:0.5rem;}

/* barre latérale */
[data-testid="stSidebar"] {background:#153F42;}
[data-testid="stSidebar"] * {color:#FFFCF8 !important;}
[data-testid="stSidebar"] [data-baseweb="select"] * {color:#153F42 !important;}
[data-testid="stSidebar"] [data-baseweb="tag"] {background:#E47768 !important;}

/* bandeau de titre */
.hero {background:#153F42; border-radius:16px; padding:16px 24px; margin-bottom:10px;}
.hero small {color:#F1B94E; letter-spacing:3px; font-size:10px;}
.hero h1 {font-family:'Playfair Display',serif; color:#FFFCF8; font-size:32px; margin:0; padding:0;}
.hero p {color:#D9E5DC; font-size:12px; margin:2px 0 0 0;}

/* cartes de chiffres clés */
.kpi {background:#FFFCF8; border:1px solid #E9E0D7; border-radius:10px; padding:5px 12px; margin:12px 0 16px 0;}
.kpi span {font-size:9px; letter-spacing:1px; color:#77766F; font-weight:700;}
.kpi div {font-family:'Playfair Display',serif; font-size:20px; font-weight:700; line-height:1.2;}

/* cadre autour des graphiques */
[data-testid="stPlotlyChart"] {background:#FFFCF8; border:1px solid #E9E0D7; border-radius:13px;}
</style>
""", unsafe_allow_html=True)


# ---------- DONNÉES ----------
@st.cache_data
def charger_donnees():
    df = pd.read_csv(Path(__file__).parent / "musees.csv", sep=";")
    for c in ["annee", "total", "payant", "gratuit", "individuel", "scolaires",
              "groupes_hors_scolaires", "moins_18_ans_hors_scolaires", "_18_25_ans"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["annee", "total"])
    df["annee"] = df["annee"].astype(int)
    return df

df = charger_donnees()


def style(fig):
    """Mise en forme commune à tous les graphiques."""
    fig.update_layout(height=HAUTEUR, paper_bgcolor="#FFFCF8", plot_bgcolor="#FFFCF8",
                      font=dict(family="DM Sans", size=10, color=PETROLE),
                      title_font=dict(family="Playfair Display", size=14),
                      margin=dict(l=12, r=12, t=40, b=12),
                      legend=dict(orientation="h", y=1.15, title=None))
    fig.update_xaxes(gridcolor="#EEE8E0", zeroline=False)
    fig.update_yaxes(showgrid=False, zeroline=False)
    return fig


def nombre(n):
    return f"{int(n):,}".replace(",", " ")


# ---------- FILTRES ----------
st.sidebar.header("Explorer")

regions = sorted(df["region"].dropna().unique())
toutes = st.sidebar.checkbox("Toutes les régions", value=True)
if toutes:
    regions_choisies = regions
else:
    regions_choisies = st.sidebar.multiselect("Régions", regions, default=regions[:1])

a_min, a_max = int(df["annee"].min()), int(df["annee"].max())
periode = st.sidebar.slider("Période", a_min, a_max, (a_min, a_max))
constant = st.sidebar.checkbox("Musées présents toutes les années")

df_f = df[df["region"].isin(regions_choisies) & df["annee"].between(*periode)]

if constant and not df_f.empty:
    nb_annees_par_musee = df_f.groupby("IDMuseofile")["annee"].nunique()
    ids = nb_annees_par_musee[nb_annees_par_musee == df_f["annee"].nunique()].index
    df_f = df_f[df_f["IDMuseofile"].isin(ids)]

if df_f.empty:
    st.warning("Aucune donnée avec ces filtres.")
    st.stop()

annee_ref = st.sidebar.selectbox("Année de référence", sorted(df_f["annee"].unique(), reverse=True))
df_ref = df_f[df_f["annee"] == annee_ref]

par_annee = df_f.groupby("annee", as_index=False).agg(
    total=("total", "sum"), payant=("payant", "sum"),
    gratuit=("gratuit", "sum"), nb_musees=("IDMuseofile", "nunique"))
par_annee["variation"] = par_annee["total"].pct_change() * 100
der = par_annee.iloc[-1]


# ---------- EN-TÊTE ET CHIFFRES CLÉS ----------
st.markdown("""
<div class="hero">
  <small>PATRIMOINE CULTUREL · FRANCE</small>
  <h1>Les musées de France</h1>
  <p>Explorer la fréquentation des musées français de 2014 à 2024</p>
</div>""", unsafe_allow_html=True)

variation = f"{der['variation']:+.1f} %" if pd.notna(der["variation"]) else "n.d."
cartes = [(f"VISITEURS EN {int(der['annee'])}", nombre(der["total"]), CORAIL),
          ("ÉVOLUTION ANNUELLE", variation, LILAS),
          ("MUSÉES RÉPONDANTS", nombre(der["nb_musees"]), PISTACHE),
          ("RECORD DE LA PÉRIODE", nombre(par_annee["total"].max()), SAFRAN)]

for col, (titre, valeur, couleur) in zip(st.columns(4), cartes):
    col.markdown(f'<div class="kpi" style="border-top:3px solid {couleur}">'
                 f'<span>{titre}</span><div>{valeur}</div></div>', unsafe_allow_html=True)


# ---------- LIGNE 1 : ÉVOLUTION ----------
c1, c2 = st.columns(2)

with c1:
    fig = px.line(par_annee, x="annee", y="total", markers=True,
                  title="Fréquentation totale par année",
                  labels={"annee": "Année", "total": "Visiteurs"},
                  color_discrete_sequence=[PETROLE])
    fig.update_yaxes(rangemode="tozero")  # axe à partir de 0 (règle 17)
    fig.update_xaxes(dtick=1)
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})

with c2:
    fig = px.bar(par_annee.dropna(subset=["variation"]), x="annee", y="variation",
                 title="Variation annuelle (%)",
                 labels={"annee": "Année", "variation": "Variation (%)"},
                 color_discrete_sequence=[CORAIL])
    fig.add_hline(y=0, line_color=PETROLE)  # ligne de zéro (règle 25)
    fig.update_xaxes(dtick=1)
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})


# ---------- LIGNE 2 : PROFIL DES VISITEURS ----------
c3, c4 = st.columns(2)

with c3:
    long = par_annee.melt(id_vars="annee", value_vars=["payant", "gratuit"],
                          var_name="type", value_name="visiteurs")
    fig = px.line(long, x="annee", y="visiteurs", color="type", markers=True,
                  title="Entrées payantes et gratuites",
                  labels={"annee": "Année", "visiteurs": "Visiteurs"},
                  color_discrete_map={"payant": PETROLE, "gratuit": SAFRAN})  # couleurs fixes (règle 24)
    fig.update_yaxes(rangemode="tozero")
    fig.update_xaxes(dtick=1)
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})

with c4:
    publics = {"individuel": "Individuels", "scolaires": "Scolaires", "groupes_hors_scolaires": "Groupes",
               "moins_18_ans_hors_scolaires": "Moins de 18 ans", "_18_25_ans": "18-25 ans"}
    somme = df_ref[list(publics)].sum().rename(index=publics).reset_index()
    somme.columns = ["public", "visiteurs"]
    fig = px.bar(somme, x="visiteurs", y="public", orientation="h",
                 title=f"Répartition des publics · {annee_ref}",
                 labels={"visiteurs": "Visiteurs", "public": ""},
                 color_discrete_sequence=[PETROLE])
    fig.update_xaxes(rangemode="tozero")
    fig.update_yaxes(categoryorder="total ascending")
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})


# ---------- LIGNE 3 : MUSÉES ET TERRITOIRES ----------
c5, c6 = st.columns(2)

with c5:
    fig = px.bar(df_ref.nlargest(10, "total"), x="total", y="nom_du_musee", orientation="h",
                 title=f"Top 10 des musées · {annee_ref}", hover_data=["ville"],
                 labels={"total": "Visiteurs", "nom_du_musee": ""},
                 color_discrete_sequence=[PETROLE])
    fig.update_xaxes(rangemode="tozero")
    fig.update_yaxes(categoryorder="total ascending", dtick=1)
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})

with c6:
    regions_top = df_ref.groupby("region", as_index=False)["total"].sum().nlargest(8, "total")
    fig = px.bar(regions_top, x="total", y="region", orientation="h",
                 title=f"Top 8 des régions · {annee_ref}",
                 labels={"total": "Visiteurs", "region": ""},
                 color_discrete_sequence=[CORAIL])
    fig.update_xaxes(rangemode="tozero")
    fig.update_yaxes(categoryorder="total ascending", dtick=1)
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})


# ---------- INTERPRÉTATION ----------
with st.expander("Interprétation des résultats"):
    st.markdown("""
**Résultats**
- Fréquentation stable de 2014 à 2019, forte chute en 2020 (environ -60 %, effet de la crise sanitaire), rebond en 2022, record en 2024.
- La reprise est surtout portée par les entrées payantes : le gratuit revient seulement à son niveau d'avant-crise.
- La fréquentation est très concentrée : l'Île-de-France représente environ 60 % des visites, et le Louvre et Versailles environ un quart du total.
- Limite : le nombre de musées répondants change selon les années, ce qui peut influencer les évolutions (case de filtre dédiée).

""")

st.caption("Source : Ministère de la Culture, fréquentation des musées de France (data.gouv.fr).   Dashboard dévéloppé par Christella DAVID")
