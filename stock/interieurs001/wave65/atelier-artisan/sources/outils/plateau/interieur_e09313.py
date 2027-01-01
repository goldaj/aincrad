"""E09313 — Maison-atelier de boîtes à laine et paire de boutons ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E09313', 'entrance_id': '109313', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2072.870000000', 'plan_z': '3252.820000000', 'game_x': '761.130004883', 'game_y': '0.059999999', 'game_z': '3034.820068359', 'angle_rad': '2.665292316', 'sx': '0.943888889', 'sy': '1.048685789', 'sz': '1.124137939', 'threshold_x': '758.491100464', 'threshold_z': '3029.705094604', 'outward_x': '-0.458494441', 'outward_z': '-0.888697276', 'shell_width': '15.706311116', 'shell_depth': '11.511172494', 'ground_storey_height': '3.765830669', 'upper_storey_height': '3.261412804', 'storeys': '3', 'door_width': '2.133188890', 'door_height': '2.875496434', 'door_local_x': '0.000000000', 'door_local_z': '5.755586247', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
