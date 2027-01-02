"""E07252 — Maison-atelier de compotiers à trois pétales rapportés et pied étroit ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E07252', 'entrance_id': '107252', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1392.720000000', 'plan_z': '2908.070000000', 'game_x': '4226.720214844', 'game_y': '0.479999989', 'game_z': '2690.070068359', 'angle_rad': '-0.252374613', 'sx': '0.835555538', 'sy': '1.083934903', 'sz': '1.060344838', 'threshold_x': '4228.075849457', 'threshold_z': '2695.327056274', 'outward_x': '0.249704052', 'outward_z': '0.968322202', 'shell_width': '13.903644156', 'shell_depth': '10.857931137', 'ground_storey_height': '3.892410237', 'upper_storey_height': '3.371037549', 'storeys': '3', 'door_width': '1.888355516', 'door_height': '2.972149504', 'door_local_x': '0.000000000', 'door_local_z': '5.428965568', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
