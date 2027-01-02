"""E08295 — Maison-atelier de pochettes à insert en arc et double barrette ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08295', 'entrance_id': '108295', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+11', 'plan_x': '-1190.210000000', 'plan_z': '3096.640000000', 'game_x': '1643.790039062', 'game_y': '0.250000000', 'game_z': '2878.639892578', 'angle_rad': '-0.130376097', 'sx': '0.836111094', 'sy': '1.007016897', 'sz': '0.846551718', 'threshold_x': '1644.353534470', 'threshold_z': '2882.937452087', 'outward_x': '0.130007057', 'outward_z': '0.991513069', 'shell_width': '13.912888599', 'shell_depth': '8.668689592', 'ground_storey_height': '3.616197678', 'upper_storey_height': '3.131822550', 'storeys': '3', 'door_width': '1.889611072', 'door_height': '2.761240332', 'door_local_x': '0.000000000', 'door_local_z': '4.334344796', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
