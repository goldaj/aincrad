"""E09455 — Maison-atelier de broches à trois perles triangulaires ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09455', 'entrance_id': '109455', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+11', 'plan_x': '-459.680000000', 'plan_z': '3272.840000000', 'game_x': '2374.320068359', 'game_y': '0.030639999', 'game_z': '3054.840087891', 'angle_rad': '0.374373109', 'sx': '1.085555577', 'sy': '0.977790475', 'sz': '1.226724142', 'threshold_x': '2372.023237915', 'threshold_z': '3060.685886841', 'outward_x': '-0.365689130', 'outward_z': '0.930737052', 'shell_width': '18.063644800', 'shell_depth': '12.561655218', 'ground_storey_height': '3.654003005', 'upper_storey_height': '3.040928377', 'storeys': '3', 'door_width': '2.453355604', 'door_height': '2.681101482', 'door_local_x': '0.000000000', 'door_local_z': '6.280827609', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=310
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
