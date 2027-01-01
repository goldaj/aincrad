"""E05126 — Maison-atelier de plumier à compartiment oblique ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E05126', 'entrance_id': '105126', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1235.280000000', 'plan_z': '2554.370000000', 'game_x': '4069.280029297', 'game_y': '0.924519956', 'game_z': '2336.370117188', 'angle_rad': '-0.122696645', 'sx': '0.931666669', 'sy': '1.007021427', 'sz': '0.928448261', 'threshold_x': '4069.861824493', 'threshold_z': '2341.088035278', 'outward_x': '0.122389021', 'outward_z': '0.992482205', 'shell_width': '15.502933371', 'shell_depth': '9.507310190', 'ground_storey_height': '3.855885045', 'upper_storey_height': '3.131836638', 'storeys': '2', 'door_width': '2.105566672', 'door_height': '2.761252753', 'door_local_x': '0.000000000', 'door_local_z': '4.753655095', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=93
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
