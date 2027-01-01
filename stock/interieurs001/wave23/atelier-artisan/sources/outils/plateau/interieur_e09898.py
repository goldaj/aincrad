"""E09898 — Maison-atelier de montage des petits mobiles de feuilles ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09898', 'entrance_id': '109898', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+00_+12', 'plan_x': '-2633.840000000', 'plan_z': '3339.520000000', 'game_x': '200.160003662', 'game_y': '-0.049999997', 'game_z': '3121.520019531', 'angle_rad': '0.546462569', 'sx': '0.757222219', 'sy': '1.000450611', 'sz': '1.174137944', 'threshold_x': '197.035973206', 'threshold_z': '3126.656127319', 'outward_x': '-0.519668219', 'outward_z': '0.854368154', 'shell_width': '12.600177724', 'shell_depth': '12.023172544', 'ground_storey_height': '3.830725390', 'upper_storey_height': '3.111401401', 'storeys': '2', 'door_width': '1.711322215', 'door_height': '2.743235576', 'door_local_x': '0.000000000', 'door_local_z': '6.011586272', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
