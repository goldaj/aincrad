"""E08483 — Maison-atelier de figurines de petits oiseaux assis ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E08483', 'entrance_id': '108483', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1989.820000000', 'plan_z': '3128.240000000', 'game_x': '844.179992676', 'game_y': '0.209999993', 'game_z': '2910.239990234', 'angle_rad': '2.660928998', 'sx': '0.997222230', 'sy': '0.990451097', 'sz': '0.935344839', 'threshold_x': '841.965729523', 'threshold_z': '2905.993670654', 'outward_x': '-0.462367733', 'outward_z': '-0.886688265', 'shell_width': '16.593777915', 'shell_depth': '9.577931152', 'ground_storey_height': '3.701315751', 'upper_storey_height': '3.080302913', 'storeys': '3', 'door_width': '2.253722241', 'door_height': '2.715816909', 'door_local_x': '0.000000000', 'door_local_z': '4.788965576', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=297
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
