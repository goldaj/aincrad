"""E09011 — Maison-atelier de plateaux de collation avec coupe et deux fruits ovales ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E09011', 'entrance_id': '109011', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2069.170000000', 'plan_z': '3209.600000000', 'game_x': '4903.169921875', 'game_y': '0.109999999', 'game_z': '2991.600097656', 'angle_rad': '2.672971742', 'sx': '1.377222210', 'sy': '1.041750550', 'sz': '1.030172428', 'threshold_x': '4900.787668457', 'threshold_z': '2986.894246216', 'outward_x': '-0.451656304', 'outward_z': '-0.892192010', 'shell_width': '22.916977579', 'shell_depth': '10.548965661', 'ground_storey_height': '3.740926226', 'upper_storey_height': '3.239844211', 'storeys': '3', 'door_width': '3.112522195', 'door_height': '2.856480009', 'door_local_x': '0.000000000', 'door_local_z': '5.274482830', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=395
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
