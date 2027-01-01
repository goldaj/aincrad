"""E07823 — Maison-atelier de jardinières à casiers en deux losanges ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E07823', 'entrance_id': '107823', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+10', 'plan_x': '-951.660000000', 'plan_z': '3008.880000000', 'game_x': '1882.339965820', 'game_y': '0.359999985', 'game_z': '2790.879882812', 'angle_rad': '-0.111177478', 'sx': '0.699444443', 'sy': '1.049811006', 'sz': '1.156896555', 'threshold_x': '1882.997148666', 'threshold_z': '2796.766623535', 'outward_x': '0.110948586', 'outward_z': '0.993826147', 'shell_width': '11.638755527', 'shell_depth': '11.846620721', 'ground_storey_height': '3.769871321', 'upper_storey_height': '3.264912227', 'storeys': '3', 'door_width': '1.580744441', 'door_height': '2.878581777', 'door_local_x': '0.000000000', 'door_local_z': '5.923310361', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
