"""E07775 — Maison-atelier de préparation des pots à feuilles rondes et fines ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E07775', 'entrance_id': '107775', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1650.910000000', 'plan_z': '3001.520000000', 'game_x': '1183.089965820', 'game_y': '0.370000005', 'game_z': '2783.520019531', 'angle_rad': '-2.526189546', 'sx': '0.865555543', 'sy': '1.008839965', 'sz': '1.204310380', 'threshold_x': '1186.649561768', 'threshold_z': '2778.485172424', 'outward_x': '0.577287723', 'outward_z': '-0.816540804', 'shell_width': '14.402844243', 'shell_depth': '12.332138290', 'ground_storey_height': '3.770034949', 'upper_storey_height': '3.137492291', 'storeys': '3', 'door_width': '1.956155528', 'door_height': '2.766239184', 'door_local_x': '0.000000000', 'door_local_z': '6.166069145', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
