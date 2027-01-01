"""E09077 — Maison-atelier de plateaux avec coupe et tranche à pastille ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09077', 'entrance_id': '109077', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1094.400000000', 'plan_z': '3218.690000000', 'game_x': '1739.599975586', 'game_y': '0.099999994', 'game_z': '3000.689941406', 'angle_rad': '-2.637367005', 'sx': '1.327222193', 'sy': '1.092456460', 'sz': '0.902586224', 'threshold_x': '1741.832633972', 'threshold_z': '2996.643818665', 'outward_x': '0.483129603', 'outward_z': '-0.875548849', 'shell_width': '22.084977288', 'shell_depth': '9.242482937', 'ground_storey_height': '3.923011148', 'upper_storey_height': '3.397539591', 'storeys': '3', 'door_width': '2.999522156', 'door_height': '2.995515613', 'door_local_x': '0.000000000', 'door_local_z': '4.621241469', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=276
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
