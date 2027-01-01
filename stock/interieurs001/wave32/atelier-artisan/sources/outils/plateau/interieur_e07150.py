"""E07150 — Maison-atelier de montage des petits supports de vigne à deux traverses ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E07150', 'entrance_id': '107150', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1677.740000000', 'plan_z': '2889.810000000', 'game_x': '1156.260009766', 'game_y': '0.509999990', 'game_z': '2671.810058594', 'angle_rad': '0.647168079', 'sx': '1.259444455', 'sy': '1.013344049', 'sz': '1.046551731', 'threshold_x': '1153.029305420', 'threshold_z': '2676.084916382', 'outward_x': '-0.602929535', 'outward_z': '0.797794444', 'shell_width': '20.957155733', 'shell_depth': '10.716689727', 'ground_storey_height': '3.786866713', 'upper_storey_height': '3.151499994', 'storeys': '3', 'door_width': '2.846344469', 'door_height': '2.778589384', 'door_local_x': '0.000000000', 'door_local_z': '5.358344864', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
