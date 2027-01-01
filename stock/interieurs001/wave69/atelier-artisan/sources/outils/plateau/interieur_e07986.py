"""E07986 — Maison-atelier de treillis à nervures en deux losanges ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07986', 'entrance_id': '107986', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+11', 'plan_x': '-1746.220000000', 'plan_z': '3041.450000000', 'game_x': '1087.780029297', 'game_y': '0.319999993', 'game_z': '2823.449951172', 'angle_rad': '-2.465975699', 'sx': '0.727777777', 'sy': '1.133410454', 'sz': '1.068965515', 'threshold_x': '1091.202792358', 'threshold_z': '2819.179172058', 'outward_x': '0.625378859', 'outward_z': '-0.780321269', 'shell_width': '12.110222212', 'shell_depth': '10.946206871', 'ground_storey_height': '4.070076940', 'upper_storey_height': '3.524906511', 'storeys': '3', 'door_width': '1.644777776', 'door_height': '3.107811464', 'door_local_x': '0.000000000', 'door_local_z': '5.473103435', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
