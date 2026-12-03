import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Musées de France", page_icon="🏛️", layout="wide")

PETROLE, CORAIL, SAFRAN, LILAS = "#153F42", "#E47768", "#F1B94E", "#A997D5"
HAUTEUR = 320  # même hauteur pour tous les graphiques (règle 22)

# ---------- STYLE (CSS) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&family=Playfair+Display:wght@600;700&display=swap');
.stApp {background:#F5F0EA; font-family:'DM Sans',sans-serif; color:#153F42;}
header, footer {visibility:hidden;}
.block-container {padding-top:1rem; padding-bottom:0.5rem; max-width:1800px;}

[data-testid="stSidebar"] {background:#153F42;}
[data-testid="stSidebar"] * {color:#FFFCF8 !important;}
[data-testid="stSidebar"] [data-baseweb="select"] * {color:#153F42 !important;}
[data-testid="stSidebar"] [data-baseweb="tag"] {background:#E47768 !important;}

.hero {background:#153F42; padding:16px 24px; margin-bottom:10px;}
.hero small {color:#F1B94E; letter-spacing:3px; font-size:10px;}
.hero h1 {font-family:'Playfair Display',serif; color:#FFFCF8; font-size:32px; margin:0; padding:0;}
.hero p {color:#D9E5DC; font-size:12px; margin:2px 0 0 0;}

/* chiffres clés : pas de boîte, un simple trait au-dessus */
.kpi {border-top:2px solid #153F42; padding-top:6px; margin:10px 0 14px 0;}
.kpi span {font-size:10px; letter-spacing:1.5px; color:#77766F; font-weight:700;}
.kpi div {font-family:'Playfair Display',serif; font-size:26px; font-weight:700; line-height:1.2;}

[data-testid="stPlotlyChart"] {background:#FFFCF8; border:1px solid #E9E0D7;}
.analyse {border-left:4px solid #E47768; background:#FFFCF8; padding:8px 12px;
          font-size:13px; margin:4px 0 10px 0;}
button[data-baseweb="tab"] {font-weight:700;}

.pied {border-top:1px solid #D9D0C5; margin-top:24px; padding:10px 0; text-align:center;
       font-size:12px; color:#77766F;}
.pied a {color:#153F42;}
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
    df["label"] = df["nom_du_musee"].fillna("Musée inconnu") + " (" + df["ville"].fillna("?") + ")"
    return df

df = charger_donnees()


# ---------- FONCTIONS D'AFFICHAGE ----------
def style(fig):
    fig.update_layout(height=HAUTEUR, paper_bgcolor="#FFFCF8", plot_bgcolor="#FFFCF8",
                      font=dict(family="DM Sans", size=10, color=PETROLE),
                      title_font=dict(family="Playfair Display", size=14),
                      margin=dict(l=12, r=12, t=40, b=12),
                      legend=dict(orientation="h", y=1.15, title=None))
    fig.update_xaxes(gridcolor="#EEE8E0", zeroline=False)
    fig.update_yaxes(showgrid=False, zeroline=False)
    return fig

def courbe(data, x, y, titre, **kw):
    fig = px.line(data, x=x, y=y, markers=True, title=titre,
                  labels={"annee": "Année", "total": "Visiteurs", "visiteurs": "Visiteurs"}, **kw)
    fig.update_yaxes(rangemode="tozero")  # axe à partir de 0 (règle 17)
    fig.update_xaxes(dtick=1)
    return fig

def barres(data, x, y, titre, couleur=PETROLE, **kw):
    fig = px.bar(data, x=x, y=y, orientation="h", title=titre, labels={x: "Visiteurs", y: ""},
                 color_discrete_sequence=[couleur], **kw)
    fig.update_xaxes(rangemode="tozero")  # règle 17
    fig.update_yaxes(categoryorder="total ascending", dtick=1)
    return fig

def graphique(fig, question, analyse):
    """Question + graphique + mini-analyse."""
    st.markdown(f"**{question}**")
    st.plotly_chart(style(fig), use_container_width=True, config={"displayModeBar": False})
    st.markdown(f'<div class="analyse">{analyse}</div>', unsafe_allow_html=True)

def nombre(n):
    return f"{int(n):,}".replace(",", " ")


# ---------- FILTRES ----------
st.sidebar.header("Explorer")
regions = sorted(df["region"].dropna().unique())
if st.sidebar.checkbox("Toutes les régions", value=True):
    regions_choisies = regions
else:
    regions_choisies = st.sidebar.multiselect("Régions", regions, default=regions[:1])

a_min, a_max = int(df["annee"].min()), int(df["annee"].max())
periode = st.sidebar.slider("Période", a_min, a_max, (a_min, a_max))
constant = st.sidebar.checkbox("Musées présents toutes les années")

df_f = df[df["region"].isin(regions_choisies) & df["annee"].between(*periode)]
if constant and not df_f.empty:
    nb_annees = df_f.groupby("IDMuseofile")["annee"].nunique()
    ids = nb_annees[nb_annees == df_f["annee"].nunique()].index
    df_f = df_f[df_f["IDMuseofile"].isin(ids)]

par_annee = df_f.groupby("annee", as_index=False).agg(
    total=("total", "sum"), payant=("payant", "sum"),
    gratuit=("gratuit", "sum"), nb_musees=("IDMuseofile", "nunique"))
if len(par_annee) < 2:
    st.warning("Choisis au moins 2 années et une région avec des données.")
    st.stop()

annee_ref = st.sidebar.selectbox("Année de référence (onglets 2 et 3)",
                                 sorted(df_f["annee"].unique(), reverse=True))
nb_top = st.sidebar.slider("Musées dans le classement", 5, 15, 10)
df_ref = df_f[df_f["annee"] == annee_ref]

par_annee["variation"] = par_annee["total"].pct_change() * 100
prem, der = par_annee.iloc[0], par_annee.iloc[-1]


# ---------- EN-TÊTE ET CHIFFRES CLÉS ----------
st.markdown("""
<div class="hero">
  <small>PATRIMOINE CULTUREL · FRANCE</small>
  <h1>Les musées de France</h1>
  <p>Comment la fréquentation a-t-elle évolué, et quelles différences entre les établissements ?</p>
</div>""", unsafe_allow_html=True)

variation = f"{der['variation']:+.1f} %" if pd.notna(der["variation"]) else "n.d."
cartes = [(f"VISITEURS EN {int(der['annee'])}", nombre(der["total"])),
          ("ÉVOLUTION ANNUELLE", variation),
          ("MUSÉES RÉPONDANTS", nombre(der["nb_musees"])),
          ("RECORD DE LA PÉRIODE", nombre(par_annee["total"].max()))]
for col, (titre, valeur) in zip(st.columns(4), cartes):
    col.markdown(f'<div class="kpi"><span>{titre}</span><div>{valeur}</div></div>',
                 unsafe_allow_html=True)


# ---------- ONGLETS ----------
onglets = st.tabs(["Évolution", "Visiteurs", "Établissements", "Synthèse"])

# ===== ONGLET 1 : ÉVOLUTION =====
with onglets[0]:
    c1, c2 = st.columns(2)
    with c1:
        bas, haut = par_annee.loc[par_annee["total"].idxmin()], par_annee.loc[par_annee["total"].idxmax()]
        graphique(courbe(par_annee, "annee", "total", "Fréquentation totale par année",
                         color_discrete_sequence=[PETROLE]),
                  "La fréquentation est-elle revenue à son niveau d'avant-crise ?",
                  f"Point bas en <b>{int(bas['annee'])}</b> ({nombre(bas['total'])} visites), "
                  f"record en <b>{int(haut['annee'])}</b> ({nombre(haut['total'])}). "
                  f"Attention : entre {par_annee['nb_musees'].min()} et {par_annee['nb_musees'].max()} "
                  f"musées ont répondu selon les années.")
    with c2:
        var = par_annee.dropna(subset=["variation"])
        pire, meil = var.loc[var["variation"].idxmin()], var.loc[var["variation"].idxmax()]
        baisse = (f"plus forte baisse en <b>{int(pire['annee'])}</b> ({pire['variation']:+.0f} %)"
                  if pire["variation"] < 0 else "aucune baisse sur la période")
        fig = px.bar(var, x="annee", y="variation", title="Variation annuelle (%)",
                     labels={"annee": "Année", "variation": "Variation (%)"},
                     color_discrete_sequence=[CORAIL])
        fig.add_hline(y=0, line_color=PETROLE)  # ligne de zéro (règle 25)
        fig.update_xaxes(dtick=1)
        graphique(fig, "Quelles années marquent une rupture ?",
                  f"{baisse.capitalize()}, plus fort rebond en <b>{int(meil['annee'])}</b> "
                  f"({meil['variation']:+.0f} %).")

# ===== ONGLET 2 : VISITEURS =====
with onglets[1]:
    c3, c4 = st.columns(2)
    with c3:
        long = par_annee.melt(id_vars="annee", value_vars=["payant", "gratuit"],
                              var_name="type", value_name="visiteurs")
        evo_p = (der["payant"] / prem["payant"] - 1) * 100
        evo_g = (der["gratuit"] / prem["gratuit"] - 1) * 100
        graphique(courbe(long, "annee", "visiteurs", "Entrées payantes et gratuites", color="type",
                         color_discrete_map={"payant": PETROLE, "gratuit": SAFRAN}),  # couleurs fixes (règle 24)
                  "Qui porte la reprise : le payant ou le gratuit ?",
                  f"Entre {int(prem['annee'])} et {int(der['annee'])}, les entrées payantes varient de "
                  f"<b>{evo_p:+.0f} %</b> et les gratuites de <b>{evo_g:+.0f} %</b>.")
    with c4:
        publics = {"individuel": "Individuels", "scolaires": "Scolaires", "groupes_hors_scolaires": "Groupes",
                   "moins_18_ans_hors_scolaires": "Moins de 18 ans", "_18_25_ans": "18-25 ans"}
        somme = df_ref[list(publics)].sum().rename(index=publics).reset_index()
        somme.columns = ["public", "visiteurs"]
        premier = somme.loc[somme["visiteurs"].idxmax()]
        part = premier["visiteurs"] / somme["visiteurs"].sum() * 100
        graphique(barres(somme, "visiteurs", "public", f"Répartition des publics · {annee_ref}"),
                  "Quels publics fréquentent les musées ?",
                  f"Le public <b>{premier['public'].lower()}</b> pèse {part:.0f} % des entrées déclarées "
                  f"en {annee_ref}. Les catégories ne sont pas toujours renseignées.")

# ===== ONGLET 3 : ÉTABLISSEMENTS =====
with onglets[2]:
    c5, c6 = st.columns(2)
    with c5:
        top = df_ref.nlargest(nb_top, "total")
        part_top = top["total"].sum() / df_ref["total"].sum() * 100
        graphique(barres(top, "total", "nom_du_musee", f"Top {nb_top} des musées · {annee_ref}",
                         hover_data=["ville"]),
                  "Les visites sont-elles réparties équitablement entre musées ?",
                  f"Non : le n°1 est <b>{top.iloc[0]['nom_du_musee']}</b>, et ces {nb_top} musées "
                  f"cumulent <b>{part_top:.0f} %</b> des visites de {annee_ref}.")
    with c6:
        reg = df_ref.groupby("region", as_index=False)["total"].sum().nlargest(8, "total")
        part_reg = reg.iloc[0]["total"] / df_ref["total"].sum() * 100
        graphique(barres(reg, "total", "region", f"Top 8 des régions · {annee_ref}", CORAIL),
                  "Quels territoires concentrent la fréquentation ?",
                  f"<b>{reg.iloc[0]['region']}</b> concentre {part_reg:.0f} % des visites de {annee_ref}.")

    st.markdown("---")
    musee = st.selectbox("Zoom sur un musée (tape pour chercher)", sorted(df_f["label"].unique()))
    m = df_f[df_f["label"] == musee].sort_values("annee")
    pic = m.loc[m["total"].idxmax()]
    c7, c8 = st.columns([1.5, 1])
    with c7:
        graphique(courbe(m, "annee", "total", f"Fréquentation : {musee}", color_discrete_sequence=[LILAS]),
                  "Ce musée suit-il la tendance nationale ?",
                  f"Pic en <b>{int(pic['annee'])}</b> ({nombre(pic['total'])} visites). "
                  f"Compare sa courbe avec celle de l'onglet Évolution.")
    with c8:
        st.dataframe(m[["annee", "total", "payant", "gratuit"]].rename(columns={
            "annee": "Année", "total": "Total", "payant": "Payant", "gratuit": "Gratuit"}),
            hide_index=True, use_container_width=True, height=HAUTEUR)

# ===== ONGLET 4 : SYNTHÈSE =====
with onglets[3]:
    s1, s2 = st.columns(2)
    with s1:
        st.markdown("""
### Comment la fréquentation a-t-elle évolué ?
Elle est stable avant 2020, s'effondre en 2020 (crise sanitaire), rebondit fortement en 2022
et atteint un record en 2024.

### Quelles différences entre établissements ?
La fréquentation est très concentrée : quelques grands musées parisiens et l'Île-de-France
captent une grande part des visites.
""")
    with s2:
        st.markdown("""
### Qui porte la reprise ?
Les entrées payantes et gratuites n'évoluent pas au même rythme (onglet Visiteurs).

### Limites
Le nombre de musées répondants varie selon les années. La case « Musées présents toutes
les années » permet de vérifier que les évolutions observées sont réelles.
""")


# ---------- PIED DE PAGE ----------
st.markdown("""
<div class="pied">
  Source des données : <a href="https://www.data.gouv.fr/datasets/frequentation-des-musees-de-france-1">
  Fréquentation des musées de France</a>, Ministère de la Culture (data.gouv.fr).<br>
  Tableau de bord développé par <b>Christella DAVID</b> · BUT VCOD
</div>""", unsafe_allow_html=True)
