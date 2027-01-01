"""E09762 — Maison-atelier de mosaïque des petits panneaux à pétales ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09762', 'entrance_id': '109762', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+12', 'plan_x': '1335.310000000', 'plan_z': '3316.720000000', 'game_x': '4169.310058594', 'game_y': '-0.020000000', 'game_z': '3098.719970703', 'angle_rad': '-2.828306055', 'sx': '1.143333293', 'sy': '0.994001031', 'sz': '1.118965534', 'threshold_x': '4171.075693359', 'threshold_z': '3093.269726563', 'outward_x': '0.308186922', 'outward_z': '-0.951325823', 'shell_width': '19.025065991', 'shell_depth': '11.458207071', 'ground_storey_height': '3.569457702', 'upper_storey_height': '3.091343206', 'storeys': '3', 'door_width': '2.583933242', 'door_height': '2.725550827', 'door_local_x': '0.000000000', 'door_local_z': '5.729103535', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=337
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
