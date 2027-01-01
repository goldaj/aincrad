"""E05204 — Maison-atelier de tournage de supports de petits encriers à socle bombé ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05204', 'entrance_id': '105204', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+09', 'plan_x': '2247.340000000', 'plan_z': '2566.650000000', 'game_x': '5081.339843750', 'game_y': '0.909999967', 'game_z': '2348.649902344', 'angle_rad': '-2.872113823', 'sx': '0.740000020', 'sy': '0.996203661', 'sz': '1.139655219', 'threshold_x': '5082.893299866', 'threshold_z': '2343.025455322', 'outward_x': '0.266229113', 'outward_z': '-0.963909778', 'shell_width': '12.313600326', 'shell_depth': '11.670069443', 'ground_storey_height': '3.577367347', 'upper_storey_height': '3.098193386', 'storeys': '3', 'door_width': '1.672400044', 'door_height': '2.731590438', 'door_local_x': '0.000000000', 'door_local_z': '5.835034721', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
