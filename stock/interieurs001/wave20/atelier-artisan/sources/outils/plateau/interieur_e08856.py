"""E08856 — Atelier des pochettes de voyage à fermoir textile ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E08856', 'entrance_id': '108856', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+11', 'plan_x': '1111.870000000', 'plan_z': '3186.010000000', 'game_x': '3945.870117188', 'game_y': '0.140000001', 'game_z': '2968.010009766', 'angle_rad': '-0.612959634', 'sx': '1.390555590', 'sy': '1.045316458', 'sz': '1.037068972', 'threshold_x': '3948.924792480', 'threshold_z': '2972.353149414', 'outward_x': '0.575290806', 'outward_z': '0.817948953', 'shell_width': '23.138845014', 'shell_depth': '10.619586273', 'ground_storey_height': '3.906347603', 'upper_storey_height': '3.250934184', 'storeys': '3', 'door_width': '3.142655633', 'door_height': '2.866257727', 'door_local_x': '0.000000000', 'door_local_z': '5.309793136', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
