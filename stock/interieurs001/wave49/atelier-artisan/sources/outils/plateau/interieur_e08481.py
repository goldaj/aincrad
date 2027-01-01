"""E08481 — Maison-atelier de montage des sacoches à rabat en double bande ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08481', 'entrance_id': '108481', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+21_+11', 'plan_x': '2575.310000000', 'plan_z': '3128.170000000', 'game_x': '5409.310058594', 'game_y': '0.209999993', 'game_z': '2910.169921875', 'angle_rad': '0.593761024', 'sx': '0.909444426', 'sy': '0.994644284', 'sz': '1.143965508', 'threshold_x': '5406.033113098', 'threshold_z': '2915.024537048', 'outward_x': '-0.559482269', 'outward_z': '0.828842320', 'shell_width': '15.133155241', 'shell_depth': '11.714206804', 'ground_storey_height': '3.808492964', 'upper_storey_height': '3.093343724', 'storeys': '2', 'door_width': '2.055344402', 'door_height': '2.727314627', 'door_local_x': '0.000000000', 'door_local_z': '5.857103402', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
