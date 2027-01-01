"""E07563 — Atelier des coupelles à plantes rampantes ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E07563', 'entrance_id': '107563', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1098.560000000', 'plan_z': '2959.690000000', 'game_x': '3932.560058594', 'game_y': '0.419999987', 'game_z': '2741.689941406', 'angle_rad': '-0.165108147', 'sx': '0.791666681', 'sy': '1.051021934', 'sz': '1.227586177', 'threshold_x': '3933.593094635', 'threshold_z': '2747.889707031', 'outward_x': '0.164359008', 'outward_z': '0.986400586', 'shell_width': '13.173333574', 'shell_depth': '12.570482452', 'ground_storey_height': '3.774219763', 'upper_storey_height': '3.268678213', 'storeys': '3', 'door_width': '1.789166699', 'door_height': '2.881902142', 'door_local_x': '0.000000000', 'door_local_z': '6.285241226', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
