"""E08002 — Maison-atelier de présentation des graines de trois sortes ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08002', 'entrance_id': '108002', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '861.080000000', 'plan_z': '3043.940000000', 'game_x': '3695.080078125', 'game_y': '0.316239983', 'game_z': '2825.939941406', 'angle_rad': '2.959554820', 'sx': '1.332777818', 'sy': '1.045355320', 'sz': '1.123275917', 'threshold_x': '3694.038919678', 'threshold_z': '2820.283796387', 'outward_x': '-0.181034110', 'outward_z': '-0.983476818', 'shell_width': '22.177422893', 'shell_depth': '11.502345395', 'ground_storey_height': '4.002665520', 'upper_storey_height': '3.251055045', 'storeys': '2', 'door_width': '3.012077869', 'door_height': '2.866364287', 'door_local_x': '0.000000000', 'door_local_z': '5.751172697', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
