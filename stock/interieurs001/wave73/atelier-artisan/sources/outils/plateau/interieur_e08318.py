"""E08318 — Maison-atelier de figurines de petits chiens couchés ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08318', 'entrance_id': '108318', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2402.180000000', 'plan_z': '3100.670000000', 'game_x': '431.820007324', 'game_y': '0.250000000', 'game_z': '2882.669921875', 'angle_rad': '-2.781531226', 'sx': '0.886111089', 'sy': '0.915778935', 'sz': '0.993103467', 'threshold_x': '433.611504822', 'threshold_z': '2877.911286926', 'outward_x': '0.352331723', 'outward_z': '-0.935875182', 'shell_width': '14.744888515', 'shell_depth': '10.169379501', 'ground_storey_height': '3.288562155', 'upper_storey_height': '2.848072488', 'storeys': '3', 'door_width': '2.002611060', 'door_height': '2.511065840', 'door_local_x': '0.000000000', 'door_local_z': '5.084689751', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
