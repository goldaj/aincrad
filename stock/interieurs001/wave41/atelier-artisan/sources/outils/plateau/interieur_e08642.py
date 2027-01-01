"""E08642 — Maison-atelier de montage des petites sacoches à poche sur côté ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08642', 'entrance_id': '108642', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1416.230000000', 'plan_z': '3152.790000000', 'game_x': '4250.229980469', 'game_y': '0.180839986', 'game_z': '2934.790039062', 'angle_rad': '-0.349065853', 'sx': '1.437222180', 'sy': '0.932585418', 'sz': '1.035344807', 'threshold_x': '4252.043017426', 'threshold_z': '2939.771317139', 'outward_x': '0.342020146', 'outward_z': '0.939692620', 'shell_width': '23.915377067', 'shell_depth': '10.601930820', 'ground_storey_height': '3.485071708', 'upper_storey_height': '2.900340651', 'storeys': '3', 'door_width': '3.248122126', 'door_height': '2.557149217', 'door_local_x': '0.000000000', 'door_local_z': '5.300965410', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
