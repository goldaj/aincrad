"""E08687 — Maison-atelier de préparation des petites tartelettes à deux décors ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08687', 'entrance_id': '108687', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1167.680000000', 'plan_z': '3160.320000000', 'game_x': '4001.679931641', 'game_y': '0.170000002', 'game_z': '2942.320068359', 'angle_rad': '-0.193731545', 'sx': '1.038333308', 'sy': '0.986282170', 'sz': '1.068103418', 'threshold_x': '4002.732774506', 'threshold_z': '2947.686453247', 'outward_x': '0.192521964', 'outward_z': '0.981292664', 'shell_width': '17.277866245', 'shell_depth': '10.937379003', 'ground_storey_height': '3.685736469', 'upper_storey_height': '3.067337548', 'storeys': '3', 'door_width': '2.346633276', 'door_height': '2.704385710', 'door_local_x': '0.000000000', 'door_local_z': '5.468689501', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
