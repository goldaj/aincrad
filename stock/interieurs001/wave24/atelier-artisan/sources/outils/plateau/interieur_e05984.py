"""E05984 — Maison-atelier de décoration des jarres à deux bandeaux ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05984', 'entrance_id': '105984', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+09', 'plan_x': '-493.280000000', 'plan_z': '2692.410000000', 'game_x': '2340.719970703', 'game_y': '0.752359986', 'game_z': '2474.409912109', 'angle_rad': '-2.450442236', 'sx': '0.712222206', 'sy': '0.975742877', 'sz': '1.243965531', 'threshold_x': '2344.779790039', 'threshold_z': '2469.502433472', 'outward_x': '0.637424016', 'outward_z': '-0.770513221', 'shell_width': '11.851377514', 'shell_depth': '12.738207036', 'ground_storey_height': '3.933219535', 'upper_storey_height': '3.034560346', 'storeys': '2', 'door_width': '1.609622186', 'door_height': '2.675486967', 'door_local_x': '0.000000000', 'door_local_z': '6.369103518', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
