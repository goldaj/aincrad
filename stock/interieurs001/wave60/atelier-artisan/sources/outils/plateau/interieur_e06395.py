"""E06395 — Maison-atelier de tasses à anse à deux courbes ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E06395', 'entrance_id': '106395', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-917.660000000', 'plan_z': '2760.030000000', 'game_x': '1916.339965820', 'game_y': '0.669999957', 'game_z': '2542.030029297', 'angle_rad': '0.373325916', 'sx': '1.441666693', 'sy': '0.951428890', 'sz': '0.977586227', 'threshold_x': '1914.514482880', 'threshold_z': '2546.690507202', 'outward_x': '-0.364714269', 'outward_z': '0.931119489', 'shell_width': '23.989333763', 'shell_depth': '10.010482960', 'ground_storey_height': '3.416581145', 'upper_storey_height': '2.958943849', 'storeys': '3', 'door_width': '3.258166725', 'door_height': '2.608818017', 'door_local_x': '0.000000000', 'door_local_z': '5.005241480', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
