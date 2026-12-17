# LE CO2 CHANGE-T-IL DE VISAGE ? | Christella DAVID
# Installer une fois : install.packages(c('readr','dplyr','tidyr','ggplot2','patchwork','scales'))
library(readr)
library(dplyr)
library(tidyr)
library(ggplot2)
library(patchwork)
library(scales)

# 1. Charger le CSV (modifier ce chemin si besoin)
fichier <- 'C:/Users/ChristellaDAVID/OneDrive - Université de Paris/BUT3/dataviz web/tp6/owid-co2-data.csv'
if (!file.exists(fichier)) stop('CSV introuvable : verifie le chemin fichier.')
d <- read_csv(fichier, show_col_types = FALSE)
champs <- c('country','iso_code','year','co2','co2_per_capita','cumulative_co2')
if (!all(champs %in% names(d))) stop('Colonnes absentes : ',paste(setdiff(champs,names(d)),collapse=', '))
pays <- d %>% filter(!is.na(iso_code), nchar(iso_code)==3, !grepl('^OWID',iso_code))
annee <- 2025 # Meme annee dans les figures 1 et 3 ; ajuster si necessaire
if (nrow(filter(pays,year==annee,!is.na(co2),!is.na(co2_per_capita)))<10)
  stop('Annee incomplete : modifie annee (par exemple 2023).')

# Noms courts et couleurs constantes
noms <- c('China'='Chine','United States'='Etats-Unis','India'='Inde',
          'Russia'='Russie','Japan'='Japon','Germany'='Allemagne',
          'Indonesia'='Indonesie','Saudi Arabia'='Arabie saoudite',
          'South Korea'='Coree du Sud','Iran'='Iran',
          'United Kingdom'='Royaume-Uni','France'='France')
fr <- function(x) ifelse(x %in% names(noms),unname(noms[x]),x)
bleu <- '#216A84'; orange <- '#DB7651'; vert <- '#408C77'; gris <- '#B9C7CC'
fmt <- label_number(big.mark=' ',decimal.mark=',',accuracy=.1)
fmt0 <- label_number(big.mark=' ',decimal.mark=',',accuracy=1)
src <- 'Source : Our World in Data | CO2 territorial, combustibles fossiles et industrie.'
style <- theme_minimal(base_size=12) + theme(
  plot.title=element_text(face='bold',size=16,colour='#18364B'),
  plot.subtitle=element_text(size=10.5,colour='#52616B'),
  plot.caption=element_text(size=9,colour='#66747C',hjust=0),
  plot.title.position='plot',plot.caption.position='plot',
  panel.grid.minor=element_blank(),panel.grid.major.y=element_blank(),
  legend.position='bottom')

# FIGURE 1 : deux indicateurs, exactement les memes pays -----------------
top <- pays %>% filter(year==annee,!is.na(co2),!is.na(co2_per_capita),co2>=0) %>%
  slice_max(co2,n=8,with_ties=FALSE) %>% mutate(nom=fr(country))
# Deux panneaux avec axes distincts : ne pas comparer les longueurs entre eux.
comparaison <- top %>% select(nom,co2,co2_per_capita) %>%
  pivot_longer(c(co2,co2_per_capita),names_to='indicateur',values_to='valeur') %>%
  mutate(indicateur=ifelse(indicateur=='co2','Total (millions de tonnes)',
                           'Par habitant (tonnes / personne)'))
p1 <- ggplot(comparaison,aes(valeur,reorder(nom,valeur),fill=indicateur)) +
  geom_col(width=.7,show.legend=FALSE) +
  geom_text(aes(label=fmt(valeur)),hjust=-.12,size=3.1,colour='#18364B') +
  facet_wrap(~indicateur,scales='free_x',nrow=1) +
  scale_fill_manual(values=c('Total (millions de tonnes)'=bleu,
                             'Par habitant (tonnes / personne)'=orange)) +
  scale_x_continuous(limits=c(0,NA),expand=expansion(mult=c(0,.27))) +
  labs(title='01  |  Deux mesures, deux lectures du meme groupe',
       subtitle=paste('Les memes 8 pays, selectionnes sur le total en',annee,'| Axes independants'),
       x='Valeur selon l unite du panneau',y=NULL,caption=src) + style +
  theme(strip.text=element_text(face='bold'),axis.text.y=element_text(size=10))
print(p1)

# FIGURE 2 : une periode courte ne raconte pas la meme histoire ---------
# Une courbe unique pour le Japon ; deux intervalles colores et etiquetes.
japon <- pays %>% filter(country=='Japan',year>=1990,year<=annee,!is.na(co2))
repere <- japon %>% filter(year %in% c(1990,2005,annee))
if(nrow(repere)!=3) stop('Donnees du Japon manquantes en 1990, 2005 ou pour l annee choisie.')
p2 <- ggplot(japon,aes(year,co2)) +
  annotate('rect',xmin=1990,xmax=2005,ymin=-Inf,ymax=Inf,fill=bleu,alpha=.09) +
  annotate('rect',xmin=2005,xmax=annee,ymin=-Inf,ymax=Inf,fill=orange,alpha=.09) +
  geom_line(colour='#244F65',linewidth=1.2) +
  geom_point(data=repere,size=3,colour=orange) +
  geom_text(data=repere,aes(label=paste0(year,' : ',fmt0(co2),' Mt')),
            vjust=-1,size=3.3,colour='#18364B',show.legend=FALSE) +
  scale_y_continuous(limits=c(0,NA),expand=expansion(mult=c(0,.16))) +
  labs(title='02  |  Une periode choisie peut inverser le constat',
       subtitle=paste('Japon : une seule courbe, deux periodes mises en evidence (1990-2005 et 2005-',annee,')'),
       x='Annee',y='Emissions annuelles (millions de tonnes de CO2)',caption=src) + style +
  theme(panel.grid.major.y=element_line(colour='#E8ECEF'))
print(p2)

# FIGURE 3 : deux periodes, deux classements -----------------------------
# Barres groupees : part du CO2 mondial de l annee et du cumul historique.
monde <- d %>% filter(country=='World',year==annee)
if(nrow(monde)!=1 || is.na(monde$co2) || is.na(monde$cumulative_co2))
  stop('La ligne World doit contenir co2 et cumulative_co2 pour l annee choisie.')
choix <- c('China','United States','India','Russia','Germany','United Kingdom')
parts <- pays %>% filter(year==annee,country %in% choix,
                         !is.na(co2),!is.na(cumulative_co2)) %>%
  mutate(nom=fr(country),`Annee actuelle`=100*co2/monde$co2,
         `Cumul historique`=100*cumulative_co2/monde$cumulative_co2) %>%
  select(nom,`Annee actuelle`,`Cumul historique`) %>%
  pivot_longer(-nom,names_to='periode',values_to='part')
if(n_distinct(parts$nom)!=6) stop('Donnees manquantes pour un des six pays.')
ordre <- parts %>% filter(periode=='Annee actuelle') %>% arrange(part) %>% pull(nom)
parts <- parts %>% mutate(nom=factor(nom,levels=ordre),
                          periode=factor(periode,levels=c('Annee actuelle','Cumul historique')))
p3 <- ggplot(parts,aes(x=part,y=nom,fill=periode)) +
  geom_col(position=position_dodge(width=.75),width=.68) +
  geom_text(aes(label=paste0(fmt(part),' %')),
            position=position_dodge(width=.75),hjust=-.1,size=3,colour='#18364B') +
  scale_fill_manual(values=c('Annee actuelle'=orange,'Cumul historique'=bleu)) +
  scale_x_continuous(limits=c(0,NA),expand=expansion(mult=c(0,.23))) +
  labs(title='03  |  Les emissions d aujourd hui ne racontent pas tout le passe',
       subtitle=paste('Six pays en',annee,': part des emissions mondiales annuelles et cumulees'),
       x='Part du CO2 mondial (%)',y=NULL,fill=NULL,caption=src) + style
print(p3)

# FIGURE 4 : contre-exemple visuel, puis correction ----------------------
# Meme deux valeurs, seule l'origine de l'axe change.
us <- pays %>% filter(country=='United States',year %in% c(1990,annee),!is.na(co2))
if(nrow(us)!=2) stop('Valeurs americaines manquantes en 1990 ou pour l annee choisie.')
us <- us %>% mutate(date=factor(year,levels=c(1990,annee)))
mini <- min(us$co2); maxi <- max(us$co2)
base <- ggplot(us,aes(date,co2)) + geom_col(fill=bleu,width=.55) +
  geom_text(aes(label=fmt0(co2)),vjust=-.6,size=3.5,colour='#18364B') +
  labs(x='Annee',y='Millions de tonnes de CO2') + style
p4a <- base + coord_cartesian(ylim=c(mini*.995,maxi*1.015)) +
  labs(title='A | Axe coupe',subtitle='Contre-exemple : ecart amplifie')
p4b <- base + scale_y_continuous(limits=c(0,NA),expand=expansion(mult=c(0,.12))) +
  labs(title='B | Axe a zero',subtitle='Correction : proportions respectees')
variation <- 100*(us$co2[us$year==annee]/us$co2[us$year==1990]-1)
p4 <- (p4a | p4b) + plot_annotation(
  title='04  |  Des chiffres exacts peuvent donner une fausse impression',
  subtitle=paste0('Etats-Unis : ',sprintf('%+.1f',variation),' % entre 1990 et ',annee),
  caption=paste('A gauche : demonstration volontairement trompeuse. A droite : correction.',src),
  theme=theme(plot.title=element_text(face='bold',size=15,colour='#18364B'),
              plot.caption=element_text(size=9,hjust=0)))
print(p4)
