"""E08672 — Maison-atelier de montage des sacoches à rabat en lanières ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08672', 'entrance_id': '108672', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2419.540000000', 'plan_z': '3158.660000000', 'game_x': '414.459991455', 'game_y': '0.170000002', 'game_z': '2940.659912109', 'angle_rad': '-2.792701338', 'sx': '1.254999980', 'sy': '1.053086758', 'sz': '0.967241383', 'threshold_x': '416.152957306', 'threshold_z': '2936.005999451', 'outward_x': '0.341856129', 'outward_z': '-0.939752301', 'shell_width': '20.883199671', 'shell_depth': '9.904551763', 'ground_storey_height': '4.032269195', 'upper_storey_height': '3.275099816', 'storeys': '2', 'door_width': '2.836299955', 'door_height': '2.887563890', 'door_local_x': '0.000000000', 'door_local_z': '4.952275882', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=281
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
