"""E08987 — Maison-atelier de reprise des couvertures de cuir rapiécées ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08987', 'entrance_id': '108987', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+11', 'plan_x': '-586.570000000', 'plan_z': '3205.750000000', 'game_x': '2247.429931641', 'game_y': '0.109999999', 'game_z': '2987.750000000', 'angle_rad': '0.367915413', 'sx': '0.939444438', 'sy': '1.005535364', 'sz': '1.245689676', 'threshold_x': '2245.135973969', 'threshold_z': '2993.701114502', 'outward_x': '-0.359671130', 'outward_z': '0.933079138', 'shell_width': '15.632355443', 'shell_depth': '12.755862278', 'ground_storey_height': '4.053313053', 'upper_storey_height': '3.127214983', 'storeys': '2', 'door_width': '2.123144429', 'door_height': '2.757177969', 'door_local_x': '0.000000000', 'door_local_z': '6.377931139', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
