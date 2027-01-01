"""E07397 — Maison-atelier de montage de petits présentoirs à parchemins inclinés ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E07397', 'entrance_id': '107397', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+10', 'plan_x': '-466.130000000', 'plan_z': '2932.120000000', 'game_x': '2367.870117188', 'game_y': '0.459999979', 'game_z': '2714.120117188', 'angle_rad': '-2.825513528', 'sx': '1.229444486', 'sy': '1.036254406', 'sz': '0.940517246', 'threshold_x': '2369.366962280', 'threshold_z': '2709.543218994', 'outward_x': '0.310842319', 'outward_z': '-0.950461494', 'shell_width': '20.457956243', 'shell_depth': '9.630896595', 'ground_storey_height': '4.177141510', 'upper_storey_height': '3.222751203', 'storeys': '2', 'door_width': '2.778544538', 'door_height': '2.841409581', 'door_local_x': '0.000000000', 'door_local_z': '4.815448297', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
