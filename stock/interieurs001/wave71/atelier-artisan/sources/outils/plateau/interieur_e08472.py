"""E08472 — Maison-atelier de pochettes à insert courbe et deux grains ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08472', 'entrance_id': '108472', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1671.360000000', 'plan_z': '3126.680000000', 'game_x': '1162.640014648', 'game_y': '0.209999993', 'game_z': '2908.679931641', 'angle_rad': '0.627620403', 'sx': '1.419444447', 'sy': '1.046087980', 'sz': '1.175000010', 'threshold_x': '1159.107297363', 'threshold_z': '2913.549445496', 'outward_x': '-0.587220312', 'outward_z': '0.809427146', 'shell_width': '23.619555596', 'shell_depth': '12.032000100', 'ground_storey_height': '3.909230782', 'upper_storey_height': '3.253333619', 'storeys': '3', 'door_width': '3.207944450', 'door_height': '2.868373242', 'door_local_x': '0.000000000', 'door_local_z': '6.016000050', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
