"""E09793 — Sangles des sacs de marche ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E09793', 'entrance_id': '109793', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+21_+12', 'plan_x': '2625.480000000', 'plan_z': '3321.270000000', 'game_x': '5459.479980469', 'game_y': '-0.023079999', 'game_z': '3103.270019531', 'angle_rad': '0.556760050', 'sx': '0.800000002', 'sy': '1.072649360', 'sz': '1.043103425', 'threshold_x': '5456.657755432', 'threshold_z': '3107.804113770', 'outward_x': '-0.528438351', 'outward_z': '0.848971678', 'shell_width': '13.312000033', 'shell_depth': '10.681379072', 'ground_storey_height': '3.851883851', 'upper_storey_height': '3.335939509', 'storeys': '3', 'door_width': '1.808000005', 'door_height': '2.941204544', 'door_local_x': '0.000000000', 'door_local_z': '5.340689536', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=412
ROLE_INDEX=35
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
