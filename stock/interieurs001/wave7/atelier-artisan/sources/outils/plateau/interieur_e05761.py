"""E05761 — Galettes aux graines grillées ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E05761', 'entrance_id': '105761', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1546.650000000', 'plan_z': '2655.980000000', 'game_x': '1287.349975586', 'game_y': '0.798079967', 'game_z': '2437.979980469', 'angle_rad': '-2.796017445', 'sx': '1.370555520', 'sy': '0.926314712', 'sz': '1.126724136', 'threshold_x': '1289.304096222', 'threshold_z': '2432.552201538', 'outward_x': '0.338737936', 'outward_z': '-0.940880763', 'shell_width': '22.806043848', 'shell_depth': '11.537655148', 'ground_storey_height': '3.733974602', 'upper_storey_height': '2.880838753', 'storeys': '2', 'door_width': '3.097455474', 'door_height': '2.539954939', 'door_local_x': '0.000000000', 'door_local_z': '5.768827574', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
