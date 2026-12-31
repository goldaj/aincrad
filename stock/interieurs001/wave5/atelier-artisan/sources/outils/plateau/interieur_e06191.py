"""E06191 — Bols à pelotes de laine ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E06191', 'entrance_id': '106191', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2131.330000000', 'plan_z': '2726.210000000', 'game_x': '702.669982910', 'game_y': '0.709999979', 'game_z': '2508.209960938', 'angle_rad': '-0.201585531', 'sx': '0.856666668', 'sy': '1.046554804', 'sz': '1.146551681', 'threshold_x': '703.845361023', 'threshold_z': '2513.961433105', 'outward_x': '0.200223006', 'outward_z': '0.979750350', 'shell_width': '14.254933355', 'shell_depth': '11.740689214', 'ground_storey_height': '3.910975302', 'upper_storey_height': '3.254785440', 'storeys': '3', 'door_width': '1.936066670', 'door_height': '2.869653272', 'door_local_x': '0.000000000', 'door_local_z': '5.870344607', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
