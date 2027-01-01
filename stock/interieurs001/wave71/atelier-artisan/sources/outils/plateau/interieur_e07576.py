"""E07576 — Maison-atelier de pots à tige haute et deux feuilles obliques ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E07576', 'entrance_id': '107576', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1419.210000000', 'plan_z': '2961.780000000', 'game_x': '4253.209960938', 'game_y': '0.419999987', 'game_z': '2743.780029297', 'angle_rad': '-0.326202036', 'sx': '1.433333354', 'sy': '1.098863482', 'sz': '1.193965572', 'threshold_x': '4255.168890686', 'threshold_z': '2749.570765991', 'outward_x': '0.320447665', 'outward_z': '0.947266221', 'shell_width': '23.850667009', 'shell_depth': '12.226207461', 'ground_storey_height': '3.946018766', 'upper_storey_height': '3.417465430', 'storeys': '3', 'door_width': '3.239333380', 'door_height': '3.013083669', 'door_local_x': '0.000000000', 'door_local_z': '6.113103731', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=186
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
