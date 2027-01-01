"""E07628 — Maison-atelier de paniers hauts à deux poignées ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07628', 'entrance_id': '107628', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2310.440000000', 'plan_z': '2972.110000000', 'game_x': '523.559997559', 'game_y': '0.409999996', 'game_z': '2754.110107422', 'angle_rad': '3.097610356', 'sx': '0.933333339', 'sy': '1.088528872', 'sz': '0.829310374', 'threshold_x': '523.373305893', 'threshold_z': '2749.868144531', 'outward_x': '-0.043968119', 'outward_z': '-0.999032935', 'shell_width': '15.530666753', 'shell_depth': '8.492138233', 'ground_storey_height': '3.908907178', 'upper_storey_height': '3.385324790', 'storeys': '3', 'door_width': '2.109333345', 'door_height': '2.984746166', 'door_local_x': '0.000000000', 'door_local_z': '4.246069117', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
