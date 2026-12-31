"""E09541 — Atelier des pochettes à rabat double ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09541', 'entrance_id': '109541', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-1953.730000000', 'plan_z': '3283.600000000', 'game_x': '880.270019531', 'game_y': '0.017600000', 'game_z': '3065.600097656', 'angle_rad': '2.586403412', 'sx': '0.890555569', 'sy': '1.065724730', 'sz': '0.842241394', 'threshold_x': '877.997001190', 'threshold_z': '3061.935522461', 'outward_x': '-0.527104127', 'outward_z': '-0.849800706', 'shell_width': '14.818844664', 'shell_depth': '8.624551870', 'ground_storey_height': '4.080659993', 'upper_storey_height': '3.314403912', 'storeys': '2', 'door_width': '2.012655585', 'door_height': '2.922217211', 'door_local_x': '0.000000000', 'door_local_z': '4.312275935', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
