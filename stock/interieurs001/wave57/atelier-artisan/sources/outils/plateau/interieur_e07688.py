"""E07688 — Maison-atelier de présentoirs de pages à cadre incliné ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07688', 'entrance_id': '107688', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '878.910000000', 'plan_z': '2982.900000000', 'game_x': '3712.909912109', 'game_y': '0.390399992', 'game_z': '2764.899902344', 'angle_rad': '2.982942215', 'sx': '0.787777755', 'sy': '1.089910269', 'sz': '0.852586184', 'threshold_x': '3712.220266266', 'threshold_z': '2760.589482422', 'outward_x': '-0.157985738', 'outward_z': '-0.987441394', 'shell_width': '13.108621836', 'shell_depth': '8.730482528', 'ground_storey_height': '3.913867775', 'upper_storey_height': '3.389620936', 'storeys': '3', 'door_width': '1.780377725', 'door_height': '2.988533957', 'door_local_x': '0.000000000', 'door_local_z': '4.365241264', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
