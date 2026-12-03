## Christella DAVID BUT3 SD - G33

# Fréquentation des musées de France (2014-2024)

Tableau de bord interactif réalisé avec Streamlit.

**Application en ligne :** https://coursdataviz-frequentationmusee.streamlit.app/

## Question traitée
Comment la fréquentation des musées a-t-elle évolué et quelles différences observe-t-on entre les établissements ?

## Données
Fréquentation des musées de France, Ministère de la Culture (data.gouv.fr). Une ligne correspond à un musée pour une année (2014 à 2024).

## Démarche
- Nettoyage : conversion des colonnes numériques et suppression des lignes sans année ni total.
- Filtres interactifs : régions, période, année de référence, et case « musées présents toutes les années » pour limiter l'effet du changement du nombre de répondants.
- Visualisations : évolution du total, variation annuelle en %, payant vs gratuit, répartition des publics, top 10 des musées, top 8 des régions.

## Résultats
- Fréquentation stable de 2014 à 2019 (60 à 66 millions de visites par an), forte chute en 2020 (environ -60 %), rebond en 2022 et record en 2024 (71 millions, +3,2 %).
- Les entrées payantes ont davantage chuté puis davantage progressé que les entrées gratuites : la reprise leur doit beaucoup.
- Les visiteurs individuels représentent environ les deux tiers des entrées.
- Forte concentration : l'Île-de-France pèse environ 60 % de la fréquentation, et le Louvre et Versailles environ un quart du total.
- Limites : le nombre de musées répondants varie selon les années (1 026 en 2024) et les catégories de public ne sont pas toujours renseignées.

## Règles d'intégrité graphique appliquées
- **Règle 17 (échelle)** : l'axe des lignes et des barres commence à 0.
- **Règle 18 (type de graphique)** : lignes pour l'évolution dans le temps, barres pour comparer des catégories.
- **Règle 20 (double axe)** : aucun graphique à double axe.
- **Règle 22 (rapport hauteur/largeur)** : tous les graphiques ont la même hauteur.
- **Règle 24 (couleurs catégorielles)** : payant et gratuit gardent les mêmes couleurs sur tous les graphiques.
- **Règle 25 (référence zéro)** : la ligne de zéro est tracée sur le graphique des variations.

## Lancer l'application en local
```
pip install -r requirements.txt
streamlit run app.py
```
