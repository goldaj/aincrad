"""E06588 — Tannerie des sentiers ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E06588', 'entrance_id': '106588', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-1858.950000000', 'plan_z': '2792.630000000', 'game_x': '975.049987793', 'game_y': '0.629999995', 'game_z': '2574.629882812', 'angle_rad': '-2.515368548', 'sx': '0.802777789', 'sy': '0.968214333', 'sz': '1.096551754', 'threshold_x': '978.340496826', 'threshold_z': '2570.080880737', 'outward_x': '0.586089539', 'outward_z': '-0.810246291', 'shell_width': '13.358222413', 'shell_depth': '11.228689964', 'ground_storey_height': '3.902871977', 'upper_storey_height': '3.011146576', 'storeys': '2', 'door_width': '1.814277804', 'door_height': '2.654843701', 'door_local_x': '0.000000000', 'door_local_z': '5.614344982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
