"""E08467 — Atelier des dragonnes de bagage enroulées ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E08467', 'entrance_id': '108467', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1784.840000000', 'plan_z': '3126.310000000', 'game_x': '4618.839843750', 'game_y': '0.209999993', 'game_z': '2908.310058594', 'angle_rad': '-2.649235260', 'sx': '1.425555520', 'sy': '0.956694067', 'sz': '0.845689646', 'threshold_x': '4620.886622009', 'threshold_z': '2904.494432678', 'outward_x': '0.472704584', 'outward_z': '-0.881220958', 'shell_width': '23.721243858', 'shell_depth': '8.659861978', 'ground_storey_height': '3.575165727', 'upper_storey_height': '2.975318547', 'storeys': '3', 'door_width': '3.221755476', 'door_height': '2.623255130', 'door_local_x': '0.000000000', 'door_local_z': '4.329930989', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=270
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
