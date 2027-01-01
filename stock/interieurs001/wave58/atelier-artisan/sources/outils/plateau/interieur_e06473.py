"""E06473 — Maison-atelier de rouleaux à deux embouts et fil traversant ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06473', 'entrance_id': '106473', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '639.990000000', 'plan_z': '2772.820000000', 'game_x': '3473.989990234', 'game_y': '0.650720000', 'game_z': '2554.820068359', 'angle_rad': '0.639488646', 'sx': '0.808333324', 'sy': '0.972790420', 'sz': '0.970689672', 'threshold_x': '3471.024008789', 'threshold_z': '2558.807946167', 'outward_x': '-0.596785208', 'outward_z': '0.802401031', 'shell_width': '13.450666504', 'shell_depth': '9.939862241', 'ground_storey_height': '3.493290398', 'upper_storey_height': '3.025378206', 'storeys': '3', 'door_width': '1.826833311', 'door_height': '2.667391332', 'door_local_x': '0.000000000', 'door_local_z': '4.969931120', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
