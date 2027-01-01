"""E06638 — Maison-atelier de tressage des rubans de deux épaisseurs ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06638', 'entrance_id': '106638', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1807.480000000', 'plan_z': '2800.430000000', 'game_x': '4641.479980469', 'game_y': '0.620000005', 'game_z': '2582.429931641', 'angle_rad': '0.214151910', 'sx': '1.419444387', 'sy': '1.086257100', 'sz': '1.112068996', 'threshold_x': '4640.269942551', 'threshold_z': '2587.993661499', 'outward_x': '-0.212518788', 'outward_z': '0.977156981', 'shell_width': '23.619554608', 'shell_depth': '11.387586522', 'ground_storey_height': '4.159278436', 'upper_storey_height': '3.378259581', 'storeys': '2', 'door_width': '3.207944316', 'door_height': '2.978516968', 'door_local_x': '0.000000000', 'door_local_z': '5.693793261', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
