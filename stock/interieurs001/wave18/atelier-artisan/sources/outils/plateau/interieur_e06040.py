"""E06040 — Atelier des coupelles à motifs de galets ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06040', 'entrance_id': '106040', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-1922.300000000', 'plan_z': '2701.720000000', 'game_x': '911.700012207', 'game_y': '0.740000010', 'game_z': '2483.719970703', 'angle_rad': '2.896548430', 'sx': '0.996666663', 'sy': '1.044239879', 'sz': '0.868103442', 'threshold_x': '910.621733932', 'threshold_z': '2479.408059082', 'outward_x': '-0.242599228', 'outward_z': '-0.970126597', 'shell_width': '16.584533274', 'shell_depth': '8.889379251', 'ground_storey_height': '3.998394495', 'upper_storey_height': '3.247586023', 'storeys': '2', 'door_width': '2.252466659', 'door_height': '2.863305747', 'door_local_x': '0.000000000', 'door_local_z': '4.444689625', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=114
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
