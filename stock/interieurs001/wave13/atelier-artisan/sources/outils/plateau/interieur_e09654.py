"""E09654 — Atelier des petits soleils en mosaïque ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09654', 'entrance_id': '109654', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+12', 'plan_x': '1245.110000000', 'plan_z': '3300.650000000', 'game_x': '4079.110107422', 'game_y': '0.000000000', 'game_z': '3082.649902344', 'angle_rad': '-2.793399486', 'sx': '1.077222278', 'sy': '1.036077738', 'sz': '1.062068986', 'threshold_x': '4080.965482330', 'threshold_z': '3077.538427124', 'outward_x': '0.341199959', 'outward_z': '-0.939990738', 'shell_width': '17.924978707', 'shell_depth': '10.875586416', 'ground_storey_height': '3.720555156', 'upper_storey_height': '3.222201765', 'storeys': '3', 'door_width': '2.434522348', 'door_height': '2.840925157', 'door_local_x': '0.000000000', 'door_local_z': '5.437793208', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
