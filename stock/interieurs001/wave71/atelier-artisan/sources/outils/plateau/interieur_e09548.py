"""E09548 — Maison-atelier de plateaux de collation avec coupe et part de gâteau ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E09548', 'entrance_id': '109548', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-782.610000000', 'plan_z': '3284.230000000', 'game_x': '2051.389892578', 'game_y': '0.015079999', 'game_z': '3066.229980469', 'angle_rad': '0.312588451', 'sx': '1.086666722', 'sy': '0.979620874', 'sz': '0.853448282', 'threshold_x': '2050.046124420', 'threshold_z': '3070.387885437', 'outward_x': '-0.307522680', 'outward_z': '0.951540751', 'shell_width': '18.082134247', 'shell_depth': '8.739310405', 'ground_storey_height': '3.517818558', 'upper_storey_height': '3.046620918', 'storeys': '3', 'door_width': '2.455866791', 'door_height': '2.686120436', 'door_local_x': '0.000000000', 'door_local_z': '4.369655202', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
