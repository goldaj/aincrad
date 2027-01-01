"""E09870 — Maison-atelier de montage de boîtes à accessoires de toilette avec anse ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E09870', 'entrance_id': '109870', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+12', 'plan_x': '-1110.680000000', 'plan_z': '3333.920000000', 'game_x': '1723.319946289', 'game_y': '-0.043679997', 'game_z': '3115.919921875', 'angle_rad': '-0.377165652', 'sx': '1.096111097', 'sy': '1.163772941', 'sz': '1.087068906', 'threshold_x': '1725.369754486', 'threshold_z': '3121.094507446', 'outward_x': '0.368286824', 'outward_z': '0.929712222', 'shell_width': '18.239288659', 'shell_depth': '11.131585598', 'ground_storey_height': '4.179108630', 'upper_storey_height': '3.619333845', 'storeys': '3', 'door_width': '2.477211080', 'door_height': '3.191065403', 'door_local_x': '0.000000000', 'door_local_z': '5.565792799', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
