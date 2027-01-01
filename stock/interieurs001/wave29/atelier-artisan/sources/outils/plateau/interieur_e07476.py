"""E07476 — Maison-atelier de préparation des pots à quatre feuilles ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E07476', 'entrance_id': '107476', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+10', 'plan_x': '1697.900000000', 'plan_z': '2943.430000000', 'game_x': '4531.899902344', 'game_y': '0.439999998', 'game_z': '2725.429931641', 'angle_rad': '2.843490420', 'sx': '1.333888881', 'sy': '0.989880025', 'sz': '1.149999951', 'threshold_x': '4530.170557404', 'threshold_z': '2719.801618652', 'outward_x': '-0.293706670', 'outward_z': '-0.955895597', 'shell_width': '22.195910980', 'shell_depth': '11.775999493', 'ground_storey_height': '3.990206382', 'upper_storey_height': '3.078526879', 'storeys': '2', 'door_width': '3.014588871', 'door_height': '2.714251030', 'door_local_x': '0.000000000', 'door_local_z': '5.887999747', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
