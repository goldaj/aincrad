"""E06949 — Atelier des feuillets à marques de cire ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06949', 'entrance_id': '106949', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-1038.840000000', 'plan_z': '2852.800000000', 'game_x': '1795.160034180', 'game_y': '0.560000002', 'game_z': '2634.800048828', 'angle_rad': '-0.345575200', 'sx': '1.029444445', 'sy': '0.948457539', 'sz': '1.225000006', 'threshold_x': '1797.284598389', 'threshold_z': '2640.701253052', 'outward_x': '0.338737928', 'outward_z': '0.940880766', 'shell_width': '17.129955560', 'shell_depth': '12.544000059', 'ground_storey_height': '3.823232340', 'upper_storey_height': '2.949702947', 'storeys': '2', 'door_width': '2.326544445', 'door_height': '2.600670572', 'door_local_x': '0.000000000', 'door_local_z': '6.272000029', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=216
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
