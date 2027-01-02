"""E08332 — Maison-atelier de broches à trois perles et feuille en travers ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08332', 'entrance_id': '108332', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1843.310000000', 'plan_z': '3103.370000000', 'game_x': '990.690002441', 'game_y': '0.248520002', 'game_z': '2885.370117188', 'angle_rad': '0.633554515', 'sx': '0.970000006', 'sy': '1.158597589', 'sz': '0.959482759', 'threshold_x': '987.781707153', 'threshold_z': '2889.329281616', 'outward_x': '-0.592013176', 'outward_z': '0.805928284', 'shell_width': '16.140800099', 'shell_depth': '9.825103451', 'ground_storey_height': '4.160523940', 'upper_storey_height': '3.603238500', 'storeys': '3', 'door_width': '2.192200014', 'door_height': '3.176874588', 'door_local_x': '0.000000000', 'door_local_z': '4.912551726', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
