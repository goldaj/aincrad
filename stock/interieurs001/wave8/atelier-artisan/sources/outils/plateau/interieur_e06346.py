"""E06346 — Atelier des assiettes à feuillage ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E06346', 'entrance_id': '106346', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1671.520000000', 'plan_z': '2751.470000000', 'game_x': '1162.479980469', 'game_y': '0.680000007', 'game_z': '2533.469970703', 'angle_rad': '0.594808220', 'sx': '1.086111128', 'sy': '1.092200756', 'sz': '1.216379347', 'threshold_x': '1158.990198364', 'threshold_z': '2538.628234863', 'outward_x': '-0.560349922', 'outward_z': '0.828255978', 'shell_width': '18.072889172', 'shell_depth': '12.455724512', 'ground_storey_height': '3.922092915', 'upper_storey_height': '3.396744351', 'storeys': '3', 'door_width': '2.454611150', 'door_height': '2.994814473', 'door_local_x': '0.000000000', 'door_local_z': '6.227862256', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=107
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
