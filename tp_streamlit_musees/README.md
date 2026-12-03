## Christella David - BUT VCOD 

# Fréquentation des musées de France (2014-2024)

Tableau de bord interactif réalisé avec Streamlit (Python).

**Application en ligne :** https://coursdataviz-frequentationmusee.streamlit.app/

## Question traitée
Comment la fréquentation des musées a-t-elle évolué et quelles différences observe-t-on entre les établissements ?

## Données
- Source : [Fréquentation des musées de France](https://www.data.gouv.fr/datasets/frequentation-des-musees-de-france-1), Ministère de la Culture (data.gouv.fr).
- Une ligne correspond à un musée pour une année, de 2014 à 2024 (plus de 12 000 lignes, environ 1 200 musées).
- Variables utilisées : année, région, musée, ville, entrées totales, payantes, gratuites et par catégorie de public.

## Contenu du tableau de bord
Le tableau de bord est organisé en quatre onglets, chacun répondant à une partie de la question.

| Onglet | Question | Visualisations |
|---|---|---|
| Évolution | La fréquentation est-elle revenue à son niveau d'avant-crise ? Quelles années marquent une rupture ? | Courbe du total annuel, variation annuelle en % |
| Visiteurs | Qui porte la reprise ? Quels publics fréquentent les musées ? | Entrées payantes et gratuites, répartition des publics |
| Établissements | Les visites sont-elles réparties équitablement ? Quels territoires concentrent la fréquentation ? | Top des musées, top des régions, zoom sur un musée |
| Synthèse | Quelle réponse à la problématique ? | Résumé des résultats et limites |

**Filtres (barre latérale)** : régions (avec case « Toutes les régions »), période, année de référence, nombre de musées dans le classement, et case « Musées présents toutes les années ».

**Analyses dynamiques** : le texte placé sous chaque graphique est calculé à partir des données filtrées. Les chiffres cités se mettent donc à jour quand on change les filtres.

## Démarche
1. Nettoyage : conversion des colonnes numériques, suppression des lignes sans année ni total.
2. Construction d'indicateurs : total annuel, variation annuelle, part des principaux musées et régions.
3. Choix des graphiques selon la nature des données : lignes pour le temps, barres pour comparer des catégories.
4. Ajout de filtres pour explorer les différences entre territoires et établissements.
5. Contrôle de la fiabilité : une case permet de ne garder que les musées présents toutes les années, afin de vérifier que les évolutions ne dépendent pas d'un changement du nombre de répondants.

## Résultats principaux
- La fréquentation est stable de 2014 à 2019, puis chute fortement en 2020 (crise sanitaire), rebondit nettement en 2022 et atteint un record en 2024.
- Les entrées payantes et gratuites n'évoluent pas au même rythme : la reprise est davantage portée par les entrées payantes.
- Les visiteurs individuels représentent la majorité des entrées déclarées.
- La fréquentation est très concentrée : quelques grands musées parisiens (Louvre, Versailles, Orsay) et la région Île-de-France captent une grande partie des visites.

## Limites et difficultés
- Le nombre de musées répondants varie selon les années (il est plus faible en 2024 que le nombre de musées présents sur toute la période), ce qui peut influencer certaines variations.
- Les catégories de public ne sont pas toujours renseignées : leur somme peut être inférieure au total.
- Découverte de streamlit donc la prise en main a pris du temps

## Règles d'intégrité graphique appliquées
- **Règle 17 (échelle appropriée)** : l'axe des lignes et des barres commence à 0.
- **Règle 18 (type de graphique)** : lignes pour l'évolution dans le temps, barres pour comparer des catégories.
- **Règle 20 (doubles axes)** : aucun graphique à double axe, un graphique correspond à une seule unité.
- **Règle 22 (rapport hauteur/largeur)** : tous les graphiques ont la même hauteur.
- **Règle 24 (couleurs catégorielles)** : payant et gratuit gardent les mêmes couleurs sur tous les graphiques.
- **Règle 25 (référence zéro)** : la ligne de zéro est tracée sur le graphique des variations annuelles.

## Lancer l'application en local
```
git clone https://github.com/christelladavid-creator/cours_dataviz.git
cd cours_dataviz/tp_streamlit_musees
pip install -r requirements.txt
streamlit run app.py
```

## Auteure
Christella DAVID, BUT VCOD
