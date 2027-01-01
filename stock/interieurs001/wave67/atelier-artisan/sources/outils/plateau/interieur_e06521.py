"""E06521 — Maison-atelier de chandeliers à trois coupelles triangulaires ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06521', 'entrance_id': '106521', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '869.200000000', 'plan_z': '2781.440000000', 'game_x': '3703.199951172', 'game_y': '0.639999986', 'game_z': '2563.439941406', 'angle_rad': '2.684316375', 'sx': '1.170000005', 'sy': '1.058734059', 'sz': '1.130172430', 'threshold_x': '3700.645185242', 'threshold_z': '2558.247971191', 'outward_x': '-0.441505866', 'outward_z': '-0.897258363', 'shell_width': '19.468800091', 'shell_depth': '11.572965682', 'ground_storey_height': '3.956489180', 'upper_storey_height': '3.292662925', 'storeys': '3', 'door_width': '2.644200012', 'door_height': '2.903048791', 'door_local_x': '0.000000000', 'door_local_z': '5.786482841', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
