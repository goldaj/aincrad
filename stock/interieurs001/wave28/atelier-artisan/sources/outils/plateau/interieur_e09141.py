"""E09141 — Maison-atelier de finition des petits médaillons à losange ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E09141', 'entrance_id': '109141', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '886.010000000', 'plan_z': '3227.870000000', 'game_x': '3720.010009766', 'game_y': '0.089999996', 'game_z': '3009.870117188', 'angle_rad': '-0.585907042', 'sx': '0.921666639', 'sy': '1.077754498', 'sz': '1.032758608', 'threshold_x': '3722.933885193', 'threshold_z': '3014.275906372', 'outward_x': '0.552955367', 'outward_z': '0.833210875', 'shell_width': '15.336532880', 'shell_depth': '10.575448142', 'ground_storey_height': '4.126721971', 'upper_storey_height': '3.351816487', 'storeys': '2', 'door_width': '2.082966605', 'door_height': '2.955202832', 'door_local_x': '0.000000000', 'door_local_z': '5.287724071', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
