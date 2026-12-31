"""E05014 — Atelier des réparateurs de petits escabeaux ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E05014', 'entrance_id': '105014', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1801.410000000', 'plan_z': '2536.490000000', 'game_x': '1032.589965820', 'game_y': '0.939999998', 'game_z': '2318.489990234', 'angle_rad': '0.649960619', 'sx': '0.877777757', 'sy': '1.080660701', 'sz': '0.827586190', 'threshold_x': '1030.025777893', 'threshold_z': '2321.863290405', 'outward_x': '-0.605155055', 'outward_z': '0.796107631', 'shell_width': '14.606221883', 'shell_depth': '8.474482585', 'ground_storey_height': '3.880652577', 'upper_storey_height': '3.360854779', 'storeys': '3', 'door_width': '1.983777732', 'door_height': '2.963171642', 'door_local_x': '0.000000000', 'door_local_z': '4.237241292', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=67
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
