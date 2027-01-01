"""E05447 — Maison-atelier de montage de bougeoirs à double socle perforé ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05447', 'entrance_id': '105447', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '1916.440000000', 'plan_z': '2605.330000000', 'game_x': '4750.439941406', 'game_y': '0.860679984', 'game_z': '2387.330078125', 'angle_rad': '-2.934771145', 'sx': '0.989444465', 'sy': '1.121992826', 'sz': '1.241379318', 'threshold_x': '4751.745118866', 'threshold_z': '2381.109668579', 'outward_x': '0.205350189', 'outward_z': '-0.978688561', 'shell_width': '16.464355904', 'shell_depth': '12.711724214', 'ground_storey_height': '4.029076240', 'upper_storey_height': '3.489397690', 'storeys': '3', 'door_width': '2.236144492', 'door_height': '3.076504330', 'door_local_x': '0.000000000', 'door_local_z': '6.355862107', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=70
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
