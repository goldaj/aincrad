"""E05117 — Maison-atelier de fabrication des petites boîtes à cuillères croisées ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05117', 'entrance_id': '105117', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '1959.320000000', 'plan_z': '2553.080000000', 'game_x': '4793.319824219', 'game_y': '0.929679990', 'game_z': '2335.080078125', 'angle_rad': '-2.875429926', 'sx': '1.394444404', 'sy': '1.071703196', 'sz': '0.837931041', 'threshold_x': '4794.448282547', 'threshold_z': '2330.940940857', 'outward_x': '0.263031230', 'outward_z': '-0.964787320', 'shell_width': '23.203554877', 'shell_depth': '8.580413865', 'ground_storey_height': '3.848486175', 'upper_storey_height': '3.332996938', 'storeys': '3', 'door_width': '3.151444352', 'door_height': '2.938610162', 'door_local_x': '0.000000000', 'door_local_z': '4.290206932', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
