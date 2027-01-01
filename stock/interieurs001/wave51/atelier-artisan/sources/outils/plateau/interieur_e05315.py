"""E05315 — Maison-atelier de supports pour lampes suspendues en spirale ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E05315', 'entrance_id': '105315', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '527.270000000', 'plan_z': '2584.920000000', 'game_x': '3361.270019531', 'game_y': '0.882319987', 'game_z': '2366.919921875', 'angle_rad': '-2.406983579', 'sx': '1.003888920', 'sy': '1.014978766', 'sz': '0.949137924', 'threshold_x': '3364.527386169', 'threshold_z': '2363.313657837', 'outward_x': '0.670297104', 'outward_z': '-0.742092846', 'shell_width': '16.704711624', 'shell_depth': '9.719172337', 'ground_storey_height': '3.792975650', 'upper_storey_height': '3.156583964', 'storeys': '3', 'door_width': '2.268788958', 'door_height': '2.783071778', 'door_local_x': '0.000000000', 'door_local_z': '4.859586168', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
