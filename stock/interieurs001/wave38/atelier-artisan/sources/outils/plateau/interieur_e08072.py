"""E08072 — Maison-atelier de préparation des petits pains à trois graines centrales ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08072', 'entrance_id': '108072', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+11', 'plan_x': '-332.840000000', 'plan_z': '3056.570000000', 'game_x': '2501.159912109', 'game_y': '0.299999982', 'game_z': '2838.570068359', 'angle_rad': '0.335103196', 'sx': '0.936666684', 'sy': '1.044439673', 'sz': '1.256896499', 'threshold_x': '2499.043553162', 'threshold_z': '2844.647423096', 'outward_x': '-0.328866627', 'outward_z': '0.944376377', 'shell_width': '15.586133628', 'shell_depth': '12.870620154', 'ground_storey_height': '3.903071060', 'upper_storey_height': '3.248207384', 'storeys': '3', 'door_width': '2.116866707', 'door_height': '2.863853585', 'door_local_x': '0.000000000', 'door_local_z': '6.435310077', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
