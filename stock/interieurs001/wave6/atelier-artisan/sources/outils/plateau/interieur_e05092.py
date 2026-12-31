"""E05092 — Mugs émaillés à soucoupes ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05092', 'entrance_id': '105092', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '1782.070000000', 'plan_z': '2548.740000000', 'game_x': '4616.069824219', 'game_y': '0.930000007', 'game_z': '2330.739990234', 'angle_rad': '-2.873684612', 'sx': '0.900555558', 'sy': '1.047350764', 'sz': '1.190517271', 'threshold_x': '4617.683378906', 'threshold_z': '2324.861986084', 'outward_x': '0.264714686', 'outward_z': '-0.964326778', 'shell_width': '14.985244483', 'shell_depth': '12.190896853', 'ground_storey_height': '3.913949806', 'upper_storey_height': '3.257260877', 'storeys': '3', 'door_width': '2.035255561', 'door_height': '2.871835796', 'door_local_x': '0.000000000', 'door_local_z': '6.095448427', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=59
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
