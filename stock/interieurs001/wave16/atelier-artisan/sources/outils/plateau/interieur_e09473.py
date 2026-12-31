"""E09473 — Atelier des suspensions de petites lanternes factices ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09473', 'entrance_id': '109473', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2259.560000000', 'plan_z': '3274.430000000', 'game_x': '574.440002441', 'game_y': '0.029999999', 'game_z': '3056.429931641', 'angle_rad': '0.315031937', 'sx': '0.776666646', 'sy': '0.956889093', 'sz': '1.250000011', 'threshold_x': '572.456982727', 'threshold_z': '3062.514965210', 'outward_x': '-0.309846837', 'outward_z': '0.950786484', 'shell_width': '12.923732990', 'shell_depth': '12.800000114', 'ground_storey_height': '3.436188733', 'upper_storey_height': '2.975925079', 'storeys': '3', 'door_width': '1.755266620', 'door_height': '2.623789893', 'door_local_x': '0.000000000', 'door_local_z': '6.400000057', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
