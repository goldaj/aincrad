"""E05792 — Maison-atelier de montage des petits loquets décoratifs à traverse ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E05792', 'entrance_id': '105792', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+09', 'plan_x': '699.150000000', 'plan_z': '2661.460000000', 'game_x': '3533.149902344', 'game_y': '0.789999962', 'game_z': '2443.459960938', 'angle_rad': '0.686088897', 'sx': '0.885555549', 'sy': '1.086853623', 'sz': '1.191379310', 'threshold_x': '3529.285542603', 'threshold_z': '2448.179605103', 'outward_x': '-0.633515899', 'outward_z': '0.773729672', 'shell_width': '14.735644333', 'shell_depth': '12.199724137', 'ground_storey_height': '3.902891362', 'upper_storey_height': '3.380114769', 'storeys': '3', 'door_width': '2.001355540', 'door_height': '2.980152635', 'door_local_x': '0.000000000', 'door_local_z': '6.099862068', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
