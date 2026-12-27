# Rendu SIG

| Fichier | Contenu |
| --- | --- |
| `madagascar_malaza.qgz` | projet QGIS (chemins relatifs, UTM 38S), couches stylées et mise en page « Carte de synthèse » |
| `madagascar_malaza_sig.gpkg` | toutes les couches vectorielles du projet |
| `rasters/` | rizières 2022-2025 (10 m), altitude et ombrage Copernicus GLO-30 (30 m) |
| `carte_synthese_sites_fosses.pdf`, `.png` | carte de synthèse exportée (A4 paysage) |
| `construire_projet_qgis.py` | script PyQGIS qui reconstruit tout le dossier à partir de `data/` et `02_geodata_processing/` |

## Couches du GeoPackage

| Couche | Entités | Source |
| --- | --- | --- |
| `sites_confirmes` | 35 | P1, inventaire final (`data/sites_inventaire.gpkg`) ; colonnes décrites dans `data/DICTIONNAIRE.md` |
| `sites_possibles` | 29 | P1, sites vus par un seul lecteur (hors statistiques) |
| `zone_etude` | 1 | carré de 6 × 6 km centré sur Malaza |
| `talwegs`, `vallees` | 57, 60 | P2, écoulement D8 sur le MNT GLO-30 |
| `sources_probables` | 172 | P2 (indice, pas une observation) |
| `plans_eau_candidats` | 23 | P1, surfaces en eau possibles, aucune confirmée comme lac |
| `fenetre_test_mahitsy_nw`, `sites_reference_mahitsy_nw` | 1, 9 | fenêtre de validation et sites vus sur le terrain en 2025 |

Les couches de validation et les vallées sont présentes mais masquées par défaut.

Pour reconstruire le dossier : `python3 sig/construire_projet_qgis.py` avec le Python fourni par QGIS (bibliothèque `qgis.core`).
