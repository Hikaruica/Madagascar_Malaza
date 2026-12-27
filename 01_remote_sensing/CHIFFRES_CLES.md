# P1 – Chiffres clés

Chaque valeur avec son intervalle de confiance à 95 %, son effectif et le fichier qui la contient (`resultats/` sauf mention).
| Étape | Mesure | Valeur [IC 95 %] | n | Fichier |
| --- | --- | --- | --- | --- |
| B | Rappel v1+v2, test Mahitsy NW | 0,875 [0,53 ; 0,98] (7/8) ; hasard 0,357, P = 0,004 | 8 | `precision_accord_mahitsy_nw.csv` |
| B | Rappel v1 seul, Mahitsy NW | 0,25 [0,07 ; 0,59] | 8 | `precision_accord_mahitsy_nw.csv` |
| B | Précision v1+v2 (candidats confirmés), Mahitsy NW | 0,229 [0,133 ; 0,365] | 48 | `precision_accord_mahitsy_nw.csv` |
| B | Kappa lecteurs Mahitsy NW, 4 codes / sans « ? » | 0,22 [−0,03 ; 0,43] / 0,81 [0,46 ; 1,0] | 63 / 41 | `accord_lecteurs_mahitsy_nw.csv` |
| B | Kappa lecteurs option (a), 4 codes / sans « ? » | 0,30 [0,14 ; 0,46] / 0,65 [0,38 ; 0,92] | 44 / 28 | `accord_option_a.csv` |
| B | Kappa entre les deux lecteurs planche 4, 4 codes / sans « ? » | 0,39 [0,30 ; 0,48] / 0,71 [0,59 ; 0,82] | 157 / 104 | `accord_lecture_4.csv` |
| B | Sites ratés dans les « 0 » du vérificateur | 0/40 = 0 [0 ; 0,09] → 0 [0 ; 34] sur 391 | 40 | `sites_rates_zeros_verificateur.csv` |
| B | Rappel de la détection v1+v2 sur les sites confirmés (50 m) | 0,66 [0,49 ; 0,79] (23/35) | 35 | `sensibilite.csv` |
| B | Inventaire final | 35 confirmés (dont Malaza), 29 possibles | – | `data/sites_inventaire.gpkg` |
| C | Diamètre à l'œil, 2025 contre 2017 (≤ 20 %), lecteurs 3 et 4 (+ 6 et 7 pour D21) | 0,88 [0,73 ; 0,95] (30/34) et 0,91 [0,77 ; 0,97] (31/34) | 34 | `controle_oeil_sites.csv` |
| C | Diamètre à l'œil, lecteurs 1-2 contre 3-4 (≤ 20 %) | 0,94 [0,81 ; 0,98] | 34 | `controle_oeil_sites.csv` |
| C | Diamètre automatique : deux dates / contre l'œil | 0,71 [0,55 ; 0,84] / 0,63 [0,46 ; 0,77] | 35 | `sensibilite.csv`, `controle_oeil_sites.csv` |
| C | Nombre d'anneaux, lecteur 1 contre 2 | 0,91 [0,78 ; 0,97] | 35 | `controle_oeil_sites.csv` |
| C | Forme des anneaux : emboîtés / accolés | 3/35 = 0,09 [0,03 ; 0,22] / 3/35 (B017, B028, Z134 ; lecteurs 5 et 8 d'accord 35/35 = 1,00 [0,90 ; 1,00]) | 35 | `sites_criteres.csv`, `forme_anneaux_lecteur5.csv`, `forme_anneaux_lecteur8.csv` |
| C | Sites en hauteur (sommet ou replat, TPI) | 31/35 = 0,89 [0,74 ; 0,95] (25 sommet, 6 replat, 4 versant) | 35 | `data/sites_inventaire.gpkg` |
| C | Médianes : diamètre / distance à la rizière / dénivelé | 62,5 m / 91 m / 2,3 m | 35 | `data/sites_inventaire.gpkg` |
| C | Malaza : diamètre (œil, bord extérieur) / automatique (axe) | 115 m / 104,7 m ; 2 anneaux (terrain) | 1 | `sites_criteres.csv` |
| D | Usage actuel, lecteur 1 contre 2 | 0,89 [0,74 ; 0,95] ; kappa 0,82 [0,63 ; 0,96] | 35 | `controle_oeil_sites.csv` |
| D | Usage automatique contre l'œil (v2) | 0,58 [0,41 ; 0,74] | 31 | `controle_oeil_sites.csv` |
| D | Usages retenus | herbe 16, cultivé 8, boisé 4, habité 3, indéterminé 4 | 35 | `data/sites_inventaire.gpkg` |
| E | Typologie (forme seule), k = 2 | silhouette 0,49 ; stabilité k-means médiane 1,00 (min 1,00), bootstrap médiane 1,00 (5e centile 0,54), sans une variable min 0,63 | 35 | `typologie_stabilite.csv` |
| E | Groupes | A : 32 simples ou accolés (≈ 59 m) ; B : 3 emboîtés, B018, B024, B031 (≈ 135 m, dénivelé 16 m) | 35 | `typologie_groupes.csv` |
| E | Comparaison forme + relief | silhouette 0,42 ; accord avec la retenue 1,00 | 35 | `typologie_stabilite_forme_relief.csv` |
| G | Surface de rizière corrigée (6 × 6 km) ; précision globale | 851 ha [732 ; 971] ; 0,975 [0,94 ; 1,00] | 100 | notebook 05, `verification_120_points_systeme.csv` |
| H | Sensibilité ±20 % : 23 cas + 5 variantes du groupe B, 4 conclusions fragiles (ci-dessous) | – | – | `sensibilite.csv`, `sensibilite_groupe_b.csv` |

**Conclusions fragiles à ±20 % (à écrire comme telles)** : rappel Mahitsy NW (0,62 si la tolérance baisse de 20 %) ; répétabilité automatique entre dates (0,83 si la tolérance monte à 24 %) ; nombre de sites « habités » de l'usage automatique (2 à 8) ; groupe B : inchangé (B018, B024, B031) avec le diamètre automatique ou ± 20 %, **mais 16 sites si l'on compte les anneaux au maximum des deux lecteurs** (le groupe B dépend de la règle « minimum ») ; emboîtement lecteurs 5 contre 8 : 30/35 = 0,86 [0,71 ; 0,94], kappa 0,21 (B031 lu simple par le lecteur 8) ; accolés B017 et B028 avec « doute » du lecteur 8 ; 13 sites sans largeur ni entrées (médiane pour la typologie ; sans ces variables, B identique).


## Mesures automatiques sous le seuil de 0,80 (meilleure valeur, cause)
- **B – détection automatique seule** : rappel 0,66 [0,49 ; 0,79] sur les 35 sites, précision 0,23 ; 3 approches (v1, v2, union) ; cause : fossés étroits sur image à 1 m, mêmes textures que pistes et diguettes. → la détection sert seulement à pré-trier, chaque site est confirmé à l'œil.
- **C – diamètre automatique** : meilleure valeur indépendante 0,71 [0,55 ; 0,84] (deux dates) ; 3 approches (deux dates, rayons/Hough, contre l'œil) ; cause : anneaux partiels, l'automatique prend l'anneau le plus marqué (D21 : 149 m contre 32 m à l'œil). → valeur retenue à l'œil (contrat atteint : 0,88-0,91).
- **D – usage automatique** : meilleure valeur 0,62 (v2, 13 sites) ; 0,58 [0,41 ; 0,74] sur 35 ; 3 approches (Dynamic World modal, probabilités + Open Buildings, sur 35 sites) ; cause : Dynamic World à 10 m pour des intérieurs de 20 à 200 pixels. → usage retenu à l'œil (contrat atteint : 0,89).
- **E** : pas bloquée (stabilité médiane 1,00), mais 2 groupes très inégaux (32 / 3) : présenter le groupe B comme une tendance.

