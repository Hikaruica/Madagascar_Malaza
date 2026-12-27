# Dictionnaire des données : inventaire des sites à fossés


Fichier : **`data/sites_inventaire.gpkg`** (EPSG:32738, UTM 38S). 
- **Couche `sites` : 35 sites confirmés** (dont **Malaza = B024**), sur la zone de 6 × 6 km (`data/zone_systeme.geojson`). Confirmé = vu comme site à fossé (`1`) par **deux lecteurs indépendants, à l'aveugle** (un second lecteur, le « vérificateur », et l'autrice de la P1). C'est la seule couche pour tes statistiques.**
- **Couche `possibles` : 29 sites vus par un seul lecteur.** À montrer à part (autre symbole), **jamais dans les statistiques**. Elle n'a que les colonnes d'identification.
- Confiance de la lecture : kappa entre les deux lecteurs sans les « ? » = 0,71 [0,59 ; 0,82] (planche 4, n = 104) et 0,65 [0,38 ; 0,92] (option (a), n = 28). Sites ratés par le vérificateur dans ses « 0 » : 0/40 [0 ; 0,09].

**Colonnes de la couche `sites`** (une valeur manquante = non mesurable, jamais estimée) :

| Colonne | Unité / valeurs | Ce que c'est |
| --- | --- | --- |
| `id` | B…, Z…, D… | B = liste du balayage, Z = détection automatique sur 6 × 6 km, D = anneau désigné à côté d'un candidat |
| `nom` | texte | « Malaza » pour B024, vide sinon |
| `source` | `reference`, `B_option_a`, `B_planche_4`, `Z_planche_4`, `D_planche_4`, `D_relecture` | lot de lecture d'où vient le site (`D_relecture` = D21, replacé sur l'anneau décrit par la lectrice puis relu à l'aveugle parmi 7 leurres, 19/12) |
| `lecteurs` | `ver+lou` | les deux lecteurs ont dit « 1 » |
| `statut` | `confirme` | toujours confirmé dans cette couche |
| `confiance` | texte | accord mesuré des deux lecteurs sur le lot du site |
| `absorbe` | id séparés par « ; » | doublons fusionnés dans ce site (fusion à 50 m, plus 2 doublons vus à l'œil) |
| `position_centre` | `candidat` ou `oeil` | `oeil` = centre placé à la main sur l'image à 1 m (D21) ; sinon centre du candidat |
| `x`, `y` | m (UTM 38S) | point du site (candidat lu) |
| `lon`, `lat` | degrés (WGS84) | même point |
| `x_centre`, `y_centre` | m (UTM 38S) | centre de l'anneau mesuré automatiquement (à utiliser pour les distances) |
| `diametre_retenu_m` | m | diamètre extérieur (bord extérieur du fossé), **moyenne de deux lecteurs à l'œil** ; répétable entre la photo de 2014 (version Wayback 2017) et 2025 à l'œil (≤ 20 %) : 30/34 = 0,88 [0,73 ; 0,95] et 31/34 = 0,91 [0,77 ; 0,97] (deux autres lecteurs) |
| `methode_diametre` | texte | comment le diamètre a été obtenu |
| `diametre_auto_m` | m | diamètre automatique (36 rayons) : **ne pas utiliser seul** (accord avec l'œil 0,63) |
| `n_anneaux_retenu` | 1, 2, 3 | nombre de fossés **concentriques**, minimum des deux lecteurs ; Malaza = 2 (terrain, Gadal) ; 1 pour un site accolé |
| `forme_anneaux` | `simple`, `emboîté`, `accolé` | remplace `emboite`. Emboîté = fossés l'un dans l'autre (B018, B024, B031) ; accolé = deux enceintes côte à côte (B017, B028, Z134 : vus par les lecteurs 5 et 8 à l'aveugle, accord 35/35 ; Z134 aussi par Lou) ; simple = 29 sites |
| `source_anneaux` | texte | origine du nombre d'anneaux |
| `largeur_fosse_m` | m | largeur du fossé (36 rayons, automatique) ; **vide pour les 13 sites où le diamètre automatique s'écarte de plus de 20 % de l'œil** (l'automatique a mesuré un autre anneau) |
| `n_entrees`, `entrees_azimuts` | nombre ; degrés depuis le nord | coupures de l'anneau principal (automatique, indicatif) ; **vide pour les 13 sites où le diamètre automatique s'écarte de plus de 20 % de l'œil** (l'automatique a mesuré un autre anneau) |
| `circularite` | 0 à 1 | 1 − écart-type du rayon / rayon (1 = cercle parfait) ; **vide pour les 13 sites où le diamètre automatique s'écarte de plus de 20 % de l'œil** (l'automatique a mesuré un autre anneau) |
| `surface_interieure_m2` | m² | surface du disque intérieur (diamètre automatique) ; **vide pour les 13 sites où le diamètre automatique s'écarte de plus de 20 % de l'œil** (l'automatique a mesuré un autre anneau) |
| `ecart_relatif_dates` | sans unité | écart de diamètre automatique entre 2017 et 2025 (erreur de mesure, pas un changement) |
| `altitude_m`, `pente_deg` | m ; degrés | Copernicus GLO-30 (2024) |
| `tpi_m` | m | altitude − moyenne de l'anneau de 150 à 500 m (positif = en hauteur) |
| `position` | `sommet`, `replat`, `versant`, `bas de pente ou fond` | règle du TPI (± 5 m) |
| `dist_riziere_m` | m | distance à la rizière la plus proche (carte RF validée, étape G) |
| `denivele_riziere_m` | m | altitude du site − altitude de cette rizière |
| `d_ndvi_seche`, `d_ndvi_humide`, `d_ndmi_…`, `d_vh_…` | sans unité ; dB pour VH | intérieur − anneau témoin de même surface, saison sèche (juil.-sept.) et humide (janv.-mars), 2022-2025 |
| `signature_fosse_ndvi_seche` | sans unité | NDVI du fossé − NDVI intérieur en saison sèche |
| `part_arbres`, `part_cultures`, `part_herbe` | 0 à 1 | probabilités moyennes Dynamic World 2025 à l'intérieur |
| `part_riziere` | 0 à 1 | part de rizière RF à l'intérieur |
| `n_batiments_interieur` | nombre | bâtiments Google Open Buildings v3 (confiance ≥ 0,70) à l'intérieur |
| `usage_auto` | 4 classes | usage automatique : **ne pas utiliser seul** (accord avec l'œil 0,58) |
| `usage_retenu` | `habite`, `cultive`, `boise`, `herbe`, `indetermine` | **usage actuel à utiliser** : à l'œil, quand les 2 lecteurs sont d'accord (31/35 = 0,89 [0,74 ; 0,95]) ; `indetermine` sinon (4 sites) |
| `usage_source` | texte | origine de `usage_retenu` |
| `hypothese_usage_passe` | texte | **hypothèse**, jamais un fait : en hauteur (sommet, replat) = type 2 de Gadal possible (précisé emboîté ou simple) ; bas de pente = type 1 possible ; versant = indéterminé |
| `type_site` | `A` ou `B` | groupe de la typologie sur la **forme seule** (étape E ; lettres pour ne pas confondre avec les types 1 et 2 de Gadal) : **A** = 32 sites simples ou accolés, ≈ 59 m ; **B** = 3 sites emboîtés, grands (≈ 135 m), plus hauts au-dessus de la rizière (dénivelé médian 16 m contre 2 m) : B018, B024 (Malaza), B031 ; silhouette 0,49 |

**Limites** : la liste peut manquer des sites que les deux lecteurs n'ont pas vus (jusqu'à 34 dans les « 0 » du vérificateur, borne haute de l'IC) ; 14 des 35 sites viennent d'un lot sans leurres (`source = B_planche_4`) : sans eux il n'en resterait que 20 ; le groupe B ne compte que 3 sites et change si l'on compte les anneaux au maximum des deux lecteurs au lieu du minimum (`sensibilite_groupe_b.csv`) ; l'emboîtement est peu répétable selon deux autres lecteurs (5 et 8 : kappa 0,21) et B031 est lu simple par le lecteur 8 ; le lecteur 8 a un doute sur les accolés B017 et B028 ; le nombre de sites « habités » dépend du seuil des bâtiments (de 2 à 8 sur ± 20 %, voir `01_remote_sensing/resultats/sensibilite.csv`).
