"""E08488 — Maison-atelier de montage des petits étuis à bride croisée ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08488', 'entrance_id': '108488', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2325.330000000', 'plan_z': '3128.890000000', 'game_x': '508.670013428', 'game_y': '0.209999993', 'game_z': '2910.889892578', 'angle_rad': '0.378212850', 'sx': '0.783888918', 'sy': '0.979830086', 'sz': '1.045689644', 'threshold_x': '506.693019714', 'threshold_z': '2915.865440063', 'outward_x': '-0.369260215', 'outward_z': '0.929326043', 'shell_width': '13.043911588', 'shell_depth': '10.707861957', 'ground_storey_height': '3.751769400', 'upper_storey_height': '3.047271568', 'storeys': '2', 'door_width': '1.771588954', 'door_height': '2.686694096', 'door_local_x': '0.000000000', 'door_local_z': '5.353930978', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
