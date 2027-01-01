"""E05333 — Atelier des pieds de lampes à doubles anneaux ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E05333', 'entrance_id': '105333', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '391.040000000', 'plan_z': '2587.520000000', 'game_x': '3225.040039062', 'game_y': '0.879999995', 'game_z': '2369.520019531', 'angle_rad': '-2.488664967', 'sx': '1.118888869', 'sy': '0.930155635', 'sz': '0.862068939', 'threshold_x': '3227.721482239', 'threshold_z': '2366.014105835', 'outward_x': '0.607514493', 'outward_z': '-0.794308593', 'shell_width': '18.618310775', 'shell_depth': '8.827585934', 'ground_storey_height': '3.340188885', 'upper_storey_height': '2.892784024', 'storeys': '3', 'door_width': '2.528688843', 'door_height': '2.550486751', 'door_local_x': '0.000000000', 'door_local_z': '4.413792967', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
