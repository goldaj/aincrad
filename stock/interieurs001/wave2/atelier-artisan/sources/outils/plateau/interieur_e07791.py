"""E07791 — Sculptures de jardin ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07791', 'entrance_id': '107791', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2110.490000000', 'plan_z': '3003.590000000', 'game_x': '723.510009766', 'game_y': '0.367639989', 'game_z': '2785.590087891', 'angle_rad': '0.012391838', 'sx': '1.020555532', 'sy': '1.072433114', 'sz': '0.930172394', 'threshold_x': '723.450995364', 'threshold_z': '2790.352204895', 'outward_x': '-0.012391521', 'outward_z': '0.999923222', 'shell_width': '16.982044049', 'shell_depth': '9.524965315', 'ground_storey_height': '4.106346394', 'upper_storey_height': '3.335266985', 'storeys': '2', 'door_width': '2.306455502', 'door_height': '2.940611599', 'door_local_x': '0.000000000', 'door_local_z': '4.762482658', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
