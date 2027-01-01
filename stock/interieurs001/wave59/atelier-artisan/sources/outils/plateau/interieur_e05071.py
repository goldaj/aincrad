"""E05071 — Maison-atelier de montage de petits bancs à deux accoudoirs ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05071', 'entrance_id': '105071', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '563.890000000', 'plan_z': '2545.420000000', 'game_x': '3397.889892578', 'game_y': '0.930320024', 'game_z': '2327.419921875', 'angle_rad': '-2.504372944', 'sx': '1.077777763', 'sy': '1.027303100', 'sz': '1.150862092', 'threshold_x': '3401.395661316', 'threshold_z': '2322.683876343', 'outward_x': '0.594963077', 'outward_z': '-0.803753032', 'shell_width': '17.934221969', 'shell_depth': '11.784827827', 'ground_storey_height': '3.839031683', 'upper_storey_height': '3.194912640', 'storeys': '3', 'door_width': '2.435777743', 'door_height': '2.816865099', 'door_local_x': '0.000000000', 'door_local_z': '5.892413913', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=27
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
