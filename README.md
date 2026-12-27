# Les sites à fossés autour de Malaza (Mahitsy, Madagascar) : eau, rizières et organisation du territoire

Dossier de Master 1 Géomatique et modélisation spatiale (GMS), Aix-Marseille Université, décembre 2026.
Partie 1 (télédétection) : Lou-Leila Moll. Parties 2 (traitement des géodonnées) et 3 (connaissances géographiques) : Martin Hoareau.

*English summary below.*

## Le sujet en bref

Les Hautes Terres de Madagascar portent des milliers d'anciens villages fortifiés entourés de fossés, occupés surtout du XVe au XVIIIe siècle. Nous étudions ceux d'un carré de 6 × 6 km centré sur **Malaza** (18,7681° S, 47,3523° E), site fouillé par le programme CNRS MADINTER, à 30 km au nord-ouest d'Antananarivo.

**Question :** comment ces sites s'organisent-ils pour contrôler l'eau et les rizières ? Elle teste le modèle de S. Gadal (types 1 et 2, unités S1 à S4, hypothèse 1 sur les sources).

## Résultats principaux

| Résultat | Valeur |
| --- | --- |
| Sites à fossés confirmés par deux lectures à l'aveugle | 35 (dont Malaza), plus 29 sites possibles |
| Formes | 29 simples, 3 emboîtés (dont Malaza), 3 accolés |
| Position | 31 sur 35 sur un sommet ou un replat ; rizière la plus proche à 91 m (médiane) |
| Rizières de la zone | 851 ha [732 ; 971], précision globale 0,975 |
| Eau permanente | aucune visible à 10 m |
| Sites contre des hauteurs tirées au hasard | pas de différence nette après correction (Holm) |
| Ontologie | 4 427 triplets, 31 sites « seigneuriaux possibles » sur 35 |

Le détail des chiffres, avec leurs intervalles de confiance, est dans [`01_remote_sensing/CHIFFRES_CLES.md`](01_remote_sensing/CHIFFRES_CLES.md).

## Contenu du dépôt

```
dossier/                  le dossier écrit (Word, français et anglais)
sig/                      rendu SIG : projet QGIS, GeoPackage, carte de synthèse
01_remote_sensing/        P1 : inventaire, formes, usages, typologie, rizières et eau (notebooks 01 à 07, scripts/)
02_geodata_processing/    P2 : réseau d'eau, sites contre hasard, organisation du système (notebooks 01 à 03)
03_geographic_knowledge/  P3 : ontologie (Turtle), graphe, raisonnement OWL 2 RL, requêtes SPARQL
data/                     données vectorielles et petits rasters (UTM 38S, EPSG:32738) ; DICTIONNAIRE.md
PARAMETRES.md             tous les réglages, leur justification et le code qui les fixe
REFERENCES.md             bibliographie (APA 7)
environment.yml           environnement Python
```

Chaque dossier de partie a son propre `README.md`, qui se lit seul.

## Ouvrir le rendu SIG

Ouvrir `sig/madagascar_malaza.qgz` dans QGIS (3.28 ou plus récent). Les chemins sont relatifs : le dossier `sig/` peut être copié tel quel. La carte de synthèse est aussi en PDF et en PNG dans le même dossier.

## Refaire les calculs

```
conda env create -f environment.yml
conda activate gms
jupyter lab
```

Les notebooks de la P1 utilisent Google Earth Engine (variable `EE_PROJECT` pour le nom du projet). L'image Esri à 1 m et les scores de détection (environ 600 Mo) ne sont pas dans le dépôt ; `PARAMETRES.md` explique comment les recréer. Lancer ensuite la P1, puis la P2, puis la P3.

## Méthode de validation

Aucune mesure n'est acceptée sans contrôle chiffré : intervalles de Wilson, kappa de Cohen, estimation de surface d'Olofsson et Stehman, comparaison au hasard et tests de sensibilité à ±20 %. Les sites, leur forme et leur usage ont été validés par lecture à l'œil, à l'aveugle, sur l'image Esri à 1 m : deux lecteurs indépendants par vignette, dont une lectrice humaine pour l'inventaire. Un assistant d'IA à vision a servi de second lecteur et à écrire une partie du code ; chaque résultat a été relu et vérifié par l'équipe.

## English summary

This repository is a Master 1 project (Geomatics, Aix-Marseille University) on ancient ditched sites (fortified villages) around Malaza, in the central Highlands of Madagascar. On a 6 × 6 km area we mapped 35 confirmed sites with Esri 1 m imagery and blind double reading, measured their shape, position and current use, mapped 851 ha of rice fields with Sentinel-2 and a random forest, and tested their spatial organisation against random points (part 2). Part 3 stores the system in an OWL ontology queried with SPARQL. The sites sit on high ground near rice valleys, but they do not differ clearly from other hilltops; only three sites have nested enclosures, Malaza among them. The written report is in `dossier/` (French and English) and the GIS project in `sig/`.
