"""E08111 — Maison-atelier de préparation des plats à quartiers de tarte ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E08111', 'entrance_id': '108111', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+11', 'plan_x': '1228.940000000', 'plan_z': '3063.170000000', 'game_x': '4062.939941406', 'game_y': '0.299319983', 'game_z': '2845.169921875', 'angle_rad': '-0.162141086', 'sx': '0.714444434', 'sy': '0.952286363', 'sz': '0.836206890', 'threshold_x': '4063.631091232', 'threshold_z': '2849.395146179', 'outward_x': '0.161431578', 'outward_z': '0.986883907', 'shell_width': '11.888355382', 'shell_depth': '8.562758552', 'ground_storey_height': '3.646304483', 'upper_storey_height': '2.961610588', 'storeys': '2', 'door_width': '1.614644421', 'door_height': '2.611169206', 'door_local_x': '0.000000000', 'door_local_z': '4.281379276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
