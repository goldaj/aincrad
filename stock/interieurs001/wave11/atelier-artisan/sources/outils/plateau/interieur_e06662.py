"""E06662 — Atelier des petites coupelles à anse ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E06662', 'entrance_id': '106662', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1879.810000000', 'plan_z': '2804.160000000', 'game_x': '954.190002441', 'game_y': '0.615360022', 'game_z': '2586.159912109', 'angle_rad': '-2.523397043', 'sx': '0.802777793', 'sy': '1.123084545', 'sz': '1.006034476', 'threshold_x': '957.175285339', 'threshold_z': '2581.962315063', 'outward_x': '0.579565662', 'outward_z': '-0.814925545', 'shell_width': '13.358222472', 'shell_depth': '10.301793036', 'ground_storey_height': '4.196966945', 'upper_storey_height': '3.492792935', 'storeys': '3', 'door_width': '1.814277812', 'door_height': '3.079497823', 'door_local_x': '0.000000000', 'door_local_z': '5.150896518', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=154
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
