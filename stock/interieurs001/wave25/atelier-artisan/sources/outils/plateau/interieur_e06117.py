"""E06117 — Maison-atelier de assemblage de supports de lanterne à anneau ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E06117', 'entrance_id': '106117', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2114.410000000', 'plan_z': '2713.650000000', 'game_x': '4948.410156250', 'game_y': '0.727399945', 'game_z': '2495.649902344', 'angle_rad': '0.281870678', 'sx': '0.823333317', 'sy': '0.982400954', 'sz': '1.216379281', 'threshold_x': '4946.677857819', 'threshold_z': '2501.631992798', 'outward_x': '-0.278152989', 'outward_z': '0.960536785', 'shell_width': '13.700266397', 'shell_depth': '12.455723834', 'ground_storey_height': '3.761613252', 'upper_storey_height': '3.055266966', 'storeys': '2', 'door_width': '1.860733297', 'door_height': '2.693743415', 'door_local_x': '0.000000000', 'door_local_z': '6.227861917', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=61
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
