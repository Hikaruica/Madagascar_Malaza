"""Construit le rendu SIG : GeoPackage, projet QGIS (chemins relatifs) et carte de synthèse.
Lancer avec le Python de QGIS : python3 sig/construire_projet_qgis.py"""
import os, shutil, subprocess
os.environ['QT_QPA_PLATFORM']='offscreen'
from qgis.core import *
from qgis.PyQt.QtGui import QColor, QFont
from qgis.PyQt.QtCore import QSizeF, QPointF
app=QgsApplication([],False); app.initQgis()
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=R+'/sig'
os.makedirs(S+'/rasters',exist_ok=True)
G=S+'/madagascar_malaza_sig.gpkg'
if os.path.exists(G): os.remove(G)
def ogr(src,lyr,name,where=None,srclyr=None):
    cmd=['ogr2ogr','-f','GPKG','-update','-t_srs','EPSG:32738',G,src,'-nln',name]+(['-where',where] if where else [])+([srclyr] if srclyr else [])
    if not os.path.exists(G): cmd.remove('-update')
    subprocess.run(cmd,check=True)
ogr(R+'/data/zone_systeme.geojson',None,'zone_etude')
ogr(R+'/data/sites_inventaire.gpkg',None,'sites_confirmes',srclyr='sites')
ogr(R+'/data/sites_inventaire.gpkg',None,'sites_possibles',srclyr='possibles')
ogr(R+'/02_geodata_processing/donnees/reseau_vallees.gpkg',None,'talwegs',srclyr='talwegs')
ogr(R+'/02_geodata_processing/donnees/reseau_vallees.gpkg',None,'vallees',srclyr='vallees')
ogr(R+'/02_geodata_processing/donnees/reseau_vallees.gpkg',None,'sources_probables',srclyr='sources_probables',where='dans_zone=1')
ogr(R+'/data/plans_eau_candidats.gpkg',None,'plans_eau_candidats')
ogr(R+'/data/fenetre_test_mahitsy_nw.geojson',None,'fenetre_test_mahitsy_nw')
ogr(R+'/data/sites_reference_gadal_accima.gpkg',None,'sites_reference_mahitsy_nw')
for f,o in [('riziere_rf_optique_systeme.tif','rizieres_2022_2025.tif'),('MNT_altitude_GLO30_systeme.tif','mnt_glo30.tif')]:
    shutil.copy(R+'/data/rasters_p1/'+f,S+'/rasters/'+o)
subprocess.run(['gdaldem','hillshade','-z','2','-q',S+'/rasters/mnt_glo30.tif',S+'/rasters/ombrage_glo30.tif'],check=True)

P=QgsProject.instance(); P.setCrs(QgsCoordinateReferenceSystem('EPSG:32738')); P.setTitle('Sites à fossés autour de Malaza')
P.writeEntryBool('Paths','/Absolute',False)
def vl(name,title): 
    l=QgsVectorLayer(f'{G}|layername={name}',title,'ogr'); assert l.isValid(),name; return l
def rl(f,title):
    l=QgsRasterLayer(S+'/rasters/'+f,title); assert l.isValid(),f; return l
omb=rl('ombrage_glo30.tif','Ombrage (Copernicus GLO-30)')
mnt=rl('mnt_glo30.tif','Altitude (m, GLO-30)')
sh=QgsColorRampShader(); sh.setColorRampType(QgsColorRampShader.Interpolated)
st=mnt.dataProvider().bandStatistics(1,QgsRasterBandStats.All)
sh.setMinimumValue(1242); sh.setMaximumValue(1468); sh.setColorRampItemList([QgsColorRampShader.ColorRampItem(1242,QColor('#f7f4e9'),'1 242 m'),QgsColorRampShader.ColorRampItem(1468,QColor('#b07a4f'),'1 468 m')])
rs=QgsRasterShader(); rs.setRasterShaderFunction(sh)
ren=QgsSingleBandPseudoColorRenderer(mnt.dataProvider(),1,rs); ren.setClassificationMin(1242); ren.setClassificationMax(1468); mnt.setRenderer(ren); mnt.setOpacity(0.55)
riz=rl('rizieres_2022_2025.tif','Rizières 2022-2025 (forêt aléatoire, Sentinel-2)')
pr=QgsPalettedRasterRenderer(riz.dataProvider(),1,[QgsPalettedRasterRenderer.Class(1,QColor('#4f9d69'),'Rizière')])
riz.setRenderer(pr); riz.setOpacity(0.6)
zone=vl('zone_etude','Zone d\'étude (6 × 6 km)')
zone.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color':'0,0,0,0','outline_color':'#222222','outline_width':'0.6','outline_style':'dash'})))
tal=vl('talwegs','Talwegs (D8, 0,25 km²)')
tal.setRenderer(QgsSingleSymbolRenderer(QgsLineSymbol.createSimple({'color':'#2b7bba','width':'0.35'})))
src=vl('sources_probables','Sources probables (têtes de vallon)')
src.setRenderer(QgsSingleSymbolRenderer(QgsMarkerSymbol.createSimple({'name':'triangle','color':'#2b7bba','size':'1.6','outline_color':'white','outline_width':'0.1'})))
src.setScaleBasedVisibility(False)
pos=vl('sites_possibles','Sites possibles (un seul lecteur)')
pos.setRenderer(QgsSingleSymbolRenderer(QgsMarkerSymbol.createSimple({'name':'circle','color':'0,0,0,0','size':'2.6','outline_color':'#7a7a7a','outline_width':'0.35'})))
sit=vl('sites_confirmes','Sites confirmés')
cats=[]
for val,lab,col,sz,shape in [('simple','Simple (29)','#d95f02',3.2,'circle'),('accolé','Accolé (3)','#7570b3',3.6,'square'),('emboîté','Emboîté (3)','#b2182b',4.6,'star')]:
    s=QgsMarkerSymbol.createSimple({'name':shape,'color':col,'size':str(sz),'outline_color':'white','outline_width':'0.3'})
    cats.append(QgsRendererCategory(val,s,lab))
sit.setRenderer(QgsCategorizedSymbolRenderer('forme_anneaux',cats))
lab=QgsPalLayerSettings(); lab.fieldName="CASE WHEN id='B024' THEN 'Malaza' ELSE '' END"; lab.isExpression=True
tf=QgsTextFormat(); tf.setFont(QFont('DejaVu Sans',9,QFont.Bold)); tf.setSize(9)
bf=QgsTextBufferSettings(); bf.setEnabled(True); bf.setSize(1); tf.setBuffer(bf); lab.setFormat(tf)
lab.placement=QgsPalLayerSettings.OrderedPositionsAroundPoint; lab.dist=1.5
sit.setLabeling(QgsVectorLayerSimpleLabeling(lab)); sit.setLabelsEnabled(True)
eau=vl('plans_eau_candidats','Plans d\'eau candidats (non confirmés)')
eau.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color':'0,0,0,0','outline_color':'#2b7bba','outline_width':'0.3','outline_style':'dot'})))
fen=vl('fenetre_test_mahitsy_nw','Fenêtre test Mahitsy NW')
fen.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color':'0,0,0,0','outline_color':'#555555','outline_width':'0.4'})))
ref=vl('sites_reference_mahitsy_nw','Sites de référence (terrain 2025)')
ref.setRenderer(QgsSingleSymbolRenderer(QgsMarkerSymbol.createSimple({'name':'diamond','color':'#1b9e77','size':'3','outline_color':'white'})))
val=vl('vallees','Vallées (P2)'); val.setRenderer(QgsSingleSymbolRenderer(QgsLineSymbol.createSimple({'color':'#9ecae1','width':'0.25'})))
order=[sit,pos,src,tal,eau,zone,ref,fen,riz,mnt,omb]
root=P.layerTreeRoot()
for l in reversed(order): P.addMapLayer(l,False)
for l in order: root.addLayer(l)
P.addMapLayer(val,False); n=root.addLayer(val); n.setItemVisibilityChecked(False)
for l in (eau,ref,fen): root.findLayer(l.id()).setItemVisibilityChecked(False)

# mise en page
lay=QgsPrintLayout(P); lay.initializeDefaults(); lay.setName('Carte de synthèse')
pc=lay.pageCollection(); pc.page(0).setPageSize('A4',QgsLayoutItemPage.Landscape)
m=QgsLayoutItemMap(lay); m.attemptMove(QgsLayoutPoint(8,18,QgsUnitTypes.LayoutMillimeters)); m.attemptResize(QgsLayoutSize(185,185,QgsUnitTypes.LayoutMillimeters))
ext=zone.extent(); ext.grow(250); m.setExtent(ext); m.setLayers([sit,pos,src,tal,zone,riz,mnt,omb]); m.setFrameEnabled(True); lay.addLayoutItem(m)
t=QgsLayoutItemLabel(lay); t.setText('Sites à fossés, rizières et réseau d\'eau autour de Malaza (Mahitsy, Madagascar)'); t.setFont(QFont('DejaVu Sans',13,QFont.Bold)); t.attemptMove(QgsLayoutPoint(8,6)); t.attemptResize(QgsLayoutSize(280,9)); lay.addLayoutItem(t)
lg=QgsLayoutItemLegend(lay); lg.setLinkedMap(m); lg.setLegendFilterByMapEnabled(False); lg.setAutoUpdateModel(False)
mdl=lg.model().rootGroup(); mdl.removeAllChildren()
for l in [sit,pos,src,tal,zone,riz,mnt]:
    nl=mdl.addLayer(l)
    if l in (riz,mnt):
        nodes=lg.model().layerLegendNodes(nl); QgsMapLayerLegendUtils.setLegendNodeOrder(nl,list(range(1,len(nodes)))); lg.model().refreshLayerLegend(nl)
lg.setTitle('Légende'); lg.attemptMove(QgsLayoutPoint(200,18)); lay.addLayoutItem(lg)
sb=QgsLayoutItemScaleBar(lay); sb.setLinkedMap(m); sb.setStyle('Single Box'); sb.setUnits(QgsUnitTypes.DistanceKilometers); sb.setNumberOfSegments(2); sb.setNumberOfSegmentsLeft(0); sb.setUnitsPerSegment(1); sb.setUnitLabel('km'); sb.setBackgroundEnabled(True); sb.setBackgroundColor(QColor(255,255,255,220)); sb.attemptMove(QgsLayoutPoint(200,128)); lay.addLayoutItem(sb)
na=QgsLayoutItemLabel(lay); na.setText('N ↑'); na.setFont(QFont('DejaVu Sans',14,QFont.Bold)); na.attemptMove(QgsLayoutPoint(178,20)); na.attemptResize(QgsLayoutSize(14,9)); lay.addLayoutItem(na)
cr=QgsLayoutItemLabel(lay); cr.setText('Projection UTM 38S (EPSG:32738). Sites : inventaire P1, lecture à l\'aveugle par deux lecteurs sur image Esri World Imagery (WorldView-3, 24/05/2025). Rizières : forêt aléatoire sur Sentinel-2 (2022-2025). Relief, talwegs et sources probables : Copernicus DEM GLO-30, analyse P2. Réalisation : Lou-Leila Moll et Martin Hoareau, Master 1 GMS, Aix-Marseille Université, décembre 2026.')
cr.setFont(QFont('DejaVu Sans',7)); cr.attemptMove(QgsLayoutPoint(200,150)); cr.attemptResize(QgsLayoutSize(90,45)); lay.addLayoutItem(cr)
P.layoutManager().addLayout(lay)
ex=QgsLayoutExporter(lay)
s=QgsLayoutExporter.ImageExportSettings(); s.dpi=200
print('png',ex.exportToImage(S+'/carte_synthese_sites_fosses.png',s))
print('pdf',ex.exportToPdf(S+'/carte_synthese_sites_fosses.pdf',QgsLayoutExporter.PdfExportSettings()))
print('save',P.write(S+'/madagascar_malaza.qgz'))
