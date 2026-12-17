# Le CO₂ change-t-il de visage ?

**Christella DAVID · BUT 3 Science des données · Data Visualization**  
**Outils :** R, `ggplot2`, `dplyr`, `tidyr`, `patchwork`, `scales`  
**Données :** [Our World in Data, CO₂ Data](https://github.com/owid/co2-data)  
**Référentiel :** [GoldenViz, Wajdi Ben Saad](https://goldenviz.org/fr/)

## Pourquoi cette question ?

Quand on demande « quel pays émet le plus de CO₂ ? », on s'attend à un nom. Pourtant, la réponse dépend de ce qu'on mesure et de la période retenue. Même avec des chiffres exacts, un choix d'échelle peut aussi donner une impression exagérée.

**Problématique : quels pays contribuent le plus aux émissions de CO₂, et comment les indicateurs et les choix graphiques modifient-ils notre interprétation ?**

J'ai choisi quatre figures complémentaires. Elles permettent de comparer les indicateurs, de prendre du recul sur le temps, puis de montrer concrètement une représentation trompeuse et sa correction. Le but n'est pas de produire beaucoup de graphiques, mais de comprendre ce que chacun permet réellement de conclure.

## Données et méthode

Le script `co2_christella_final.R` lit localement le fichier `owid-co2-data.csv` d'Our World in Data. **Le CSV n'est pas publié sur GitHub.** Les comparaisons principales portent sur **2025**, à condition que cette année soit disponible dans la version téléchargée.

- `co2` : émissions territoriales annuelles de CO₂, en **millions de tonnes (Mt)**.
- `co2_per_capita` : émissions territoriales annuelles **par habitant**, en tonnes.
- `cumulative_co2` : émissions territoriales **cumulées** depuis le début de la série historique disponible.
- `country`, `year`, `iso_code` : identification des pays et des années. Les agrégats OWID sont exclus des comparaisons entre pays.

Le périmètre concerne principalement le CO₂ des combustibles fossiles et de l'industrie, **hors changement d'usage des sols**. Les valeurs manquantes ne sont pas assimilées à zéro. Les sélections de pays varient selon la question, et sont précisées sous chaque figure.

## 01. Deux mesures, deux lectures du même groupe

![Émissions totales et émissions par habitant](cours_dataviz/image/Rplot.png)

**Ce que je compare.** Les **huit pays ayant les émissions totales les plus élevées** en 2025 sont affichés deux fois : à gauche en millions de tonnes, à droite en tonnes par habitant. Les pays restent identiques, seul l'indicateur change.

**Ce que cela signifie.** Le classement en volume montre les contributions annuelles les plus importantes. Celui par habitant rapporte ces émissions à la taille de la population. Un pays peut donc occuper une place élevée dans le premier sans avoir le même rang dans le second. **Le panneau par habitant n'est pas un classement mondial des huit premiers pays par habitant.**

**Précaution.** Les axes des deux panneaux ont des unités et des amplitudes différentes : on compare les pays *à l'intérieur* de chaque panneau, pas les longueurs des barres entre les deux panneaux. Les tonnes par habitant représentent une moyenne nationale, pas les émissions personnelles de chaque résident.

## 02. Une période choisie peut inverser le constat

![Évolution des émissions du Japon selon la période observée](cours_dataviz/image/Rplot1.png)

**Ce que je compare.** Une seule courbe représente les émissions annuelles du **Japon de 1990 à 2025**. Deux plages colorées distinguent **1990–2005** et **2005–2025** ; les années charnières sont signalées.

**Ce que cela signifie.** La première fenêtre montre une évolution différente de la seconde : observer seulement le début de la série peut conduire à parler d'augmentation, tandis que regarder la période suivante conduit à parler de diminution. Ce n'est pas une contradiction : **les dates retenues changent la question**.

**Précaution.** Les deux fenêtres n'ont pas la même durée. Il ne faut donc pas comparer leurs variations totales comme si elles représentaient des rythmes annuels identiques. Garder toute la courbe visible permet de ne pas isoler artificiellement une période favorable à une conclusion.

## 03. Les émissions d'aujourd'hui ne racontent pas tout le passé

![Parts annuelles et cumulées des émissions mondiales](cours_dataviz/image/Rplot2.png)

**Ce que je compare.** Pour **six pays sélectionnés** (Chine, États-Unis, Inde, Russie, Allemagne et Royaume-Uni), les barres opposent leur **part des émissions mondiales de 2025** à leur **part des émissions historiques cumulées**.

**Ce que cela signifie.** Un pays très présent dans les émissions d'une année peut avoir un poids relatif différent dans le cumul historique. À l'inverse, un pays dont les émissions actuelles sont plus modestes peut conserver une part importante du total accumulé. Les deux indicateurs éclairent donc des dimensions distinctes de la contribution au CO₂.

**Précaution.** Les pourcentages ont deux dénominateurs différents : le total mondial de **l'année** et le total mondial **cumulé**. Ce graphique ne représente ni la responsabilité individuelle, ni l'ensemble des gaz à effet de serre. Les six pays sont une sélection explicite, pas un classement exhaustif.

## 04. Des chiffres exacts peuvent donner une fausse impression

![Axe tronqué comparé à un axe commençant à zéro](cours_dataviz/image/Rplot3.png)

**Ce que je compare.** Les émissions annuelles des **États-Unis en 1990 et en 2025** sont représentées deux fois, avec les **mêmes valeurs**.

- **À gauche :** l'axe vertical est tronqué. La différence entre les deux barres paraît amplifiée.
- **À droite :** l'axe commence à zéro. Les hauteurs représentent les volumes dans leurs proportions réelles.

**Ce que cela signifie.** Une représentation peut orienter l'impression du lecteur sans falsifier les chiffres. Le panneau de gauche est **un contre-exemple volontaire**, montré uniquement avec sa correction. Le pourcentage de variation affiché dans le titre permet de confronter l'effet visuel à la différence calculée.

**Précaution.** Commencer les barres à zéro est indispensable pour une comparaison honnête de leurs longueurs. Cela n'interdit pas d'analyser les petites variations : il faut simplement les annoncer clairement, plutôt que les grossir graphiquement.

## Les choix GoldenViz appliqués

Je me suis appuyée sur les recommandations du [cours GoldenViz](https://goldenviz.org/fr/) pour améliorer **la complétude, la lisibilité et l'intégrité** des figures.

| Règle GoldenViz | Application concrète |
|---|---|
| **1 — Titre clair** | Chaque titre indique la question ou le piège étudié, plutôt qu'un simple nom de variable. |
| **3 — Unités explicites** | Les Mt, les tonnes par habitant et les pourcentages sont distingués. |
| **9 — Étiquetage direct** | Les valeurs sont indiquées près des barres et les années repères sur la courbe du Japon. |
| **12 — Trier les barres** | Les classements sont ordonnés pour faciliter la lecture. |
| **16 — Économie visuelle** | Peu de pays par figure, fond sobre, pas d'effets décoratifs inutiles. |
| **17 — Échelle appropriée** | Les barres analytiques partent de zéro ; l'axe tronqué est isolé et signalé comme contre-exemple. |
| **18 — Type de graphique adapté** | Barres pour comparer les pays ; courbe pour montrer l'évolution annuelle. |
| **20 — Éviter les doubles axes** | Les mesures de la figure 1 sont séparées en panneaux, sans double axe vertical. |
| **24 — Couleurs cohérentes** | Une palette restreinte distingue les indicateurs et les périodes sans multiplier les couleurs. |

L'amélioration ne consiste pas à rendre chaque figure plus spectaculaire, mais à **éviter qu'un choix graphique suggère une conclusion non justifiée**.

## Limites de l'analyse

- Les émissions sont attribuées au **territoire de production**, pas nécessairement au pays qui consomme les biens fabriqués.
- Le jeu d'indicateurs étudié ne couvre **ni tous les gaz à effet de serre, ni les émissions dues au changement d'usage des sols**.
- Les émissions **par habitant** sont des moyennes : elles masquent les différences entre personnes et secteurs.
- Le classement de la figure 1 dépend de la **sélection des huit pays** ; la figure 3 compare volontairement **six pays**.
- Les séries et les chiffres récents peuvent être **révisés** par les producteurs de données. Les conclusions chiffrées doivent être relues après toute mise à jour du CSV.
- Les émissions historiques cumulées sont un indicateur utile du passé, mais elles ne résument pas à elles seules les responsabilités climatiques.

## Conclusion

Au début, la question semblait simple : « qui émet le plus ? ». Les quatre figures montrent pourquoi il faut la préciser. **Le volume annuel** mesure le poids actuel d'un pays ; **le chiffre par habitant** change la base de comparaison ; **la période et le cumul historique** apportent une autre lecture ; enfin, **l'échelle** peut amplifier visuellement une différence réelle.

Je retiens qu'un graphique n'est pas seulement une façon de montrer des nombres. C'est aussi une suite de décisions. Pour communiquer sans induire en erreur, il faut rendre ces décisions visibles et choisir la représentation qui correspond vraiment à la question posée.

## Reproduire l'analyse

Le dépôt contient le **script R**, ce README et les **quatre images PNG**. Les données restent en local.

1. Télécharger le CSV depuis [Our World in Data](https://github.com/owid/co2-data).
2. Adapter la variable `fichier` au début du script R pour pointer vers le CSV local.
3. Installer les bibliothèques si nécessaire :

   ```r
   install.packages(c('readr', 'dplyr', 'tidyr', 'ggplot2', 'patchwork', 'scales'))
   ```

4. Dans RStudio, exécuter le script `co2_christella_final.R` et afficher `p1`, `p2`, `p3`, `p4` avec `print(p1)` etc.
5. Enregistrer manuellement les figures en PNG sous les noms `Rplot.png`, `Rplot1.png`, `Rplot2.png`, `Rplot3.png` dans `cours_dataviz/image/`.

**Organisation supposée pour les liens d'images :** ce `README.md` se trouve à la racine du dépôt, au même niveau que le dossier `cours_dataviz/`. Si tu places le README ailleurs, adapte les chemins relatifs des quatre images.

### Références

- [Our World in Data — CO₂ Data](https://github.com/owid/co2-data)
- [Our World in Data — page du jeu de données](https://ourworldindata.org/datasets/emissions/owid-co2)
- [Wajdi Ben Saad — GoldenViz, *Les 25 règles d'or de la visualisation de données*](https://goldenviz.org/fr/)
