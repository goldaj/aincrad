"""E08154 — Maison-atelier de montage des supports de plantes à une traverse ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E08154', 'entrance_id': '108154', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+21_+11', 'plan_x': '2544.950000000', 'plan_z': '3070.570000000', 'game_x': '5378.950195312', 'game_y': '0.289719999', 'game_z': '2852.570068359', 'angle_rad': '0.571944399', 'sx': '1.263888925', 'sy': '0.958629549', 'sz': '1.100000005', 'threshold_x': '5375.901773987', 'threshold_z': '2857.305736389', 'outward_x': '-0.541268019', 'outward_z': '0.840850125', 'shell_width': '21.031111719', 'shell_depth': '11.264000047', 'ground_storey_height': '3.864235710', 'upper_storey_height': '2.981337896', 'storeys': '2', 'door_width': '2.856388971', 'door_height': '2.628562222', 'door_local_x': '0.000000000', 'door_local_z': '5.632000024', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=171
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
