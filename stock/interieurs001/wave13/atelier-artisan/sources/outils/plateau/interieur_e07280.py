"""E07280 — Atelier des brassards de tissu brodé ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07280', 'entrance_id': '107280', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2344.160000000', 'plan_z': '2912.230000000', 'game_x': '489.839996338', 'game_y': '0.479999989', 'game_z': '2694.229980469', 'angle_rad': '0.261450304', 'sx': '1.330555610', 'sy': '0.987722099', 'sz': '0.829310327', 'threshold_x': '488.742464523', 'threshold_z': '2698.331751404', 'outward_x': '-0.258481840', 'outward_z': '0.966016117', 'shell_width': '22.140445344', 'shell_depth': '8.492137749', 'ground_storey_height': '3.691117483', 'upper_storey_height': '3.071815727', 'storeys': '3', 'door_width': '3.007055678', 'door_height': '2.708333995', 'door_local_x': '0.000000000', 'door_local_z': '4.246068875', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
