"""E08849 — Maison-atelier de petits étuis à fermoir rond et patte ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E08849', 'entrance_id': '108849', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1073.670000000', 'plan_z': '3184.830000000', 'game_x': '1760.329956055', 'game_y': '0.142680004', 'game_z': '2966.830078125', 'angle_rad': '-2.690599564', 'sx': '0.888333316', 'sy': '1.142092586', 'sz': '1.058620675', 'threshold_x': '1762.692374878', 'threshold_z': '2961.951874390', 'outward_x': '0.435859544', 'outward_z': '-0.900014699', 'shell_width': '14.781866380', 'shell_depth': '10.840275712', 'ground_storey_height': '4.101254475', 'upper_storey_height': '3.551907941', 'storeys': '3', 'door_width': '2.007633294', 'door_height': '3.131617870', 'door_local_x': '0.000000000', 'door_local_z': '5.420137856', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
