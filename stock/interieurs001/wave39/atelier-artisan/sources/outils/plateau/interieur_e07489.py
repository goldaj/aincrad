"""E07489 — Maison-atelier de préparation des pots à feuilles asymétriques ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E07489', 'entrance_id': '107489', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2409.170000000', 'plan_z': '2946.300000000', 'game_x': '5243.169921875', 'game_y': '0.436800003', 'game_z': '2728.300048828', 'angle_rad': '0.205250715', 'sx': '1.316111168', 'sy': '1.058574796', 'sz': '0.829310353', 'threshold_x': '5242.304519424', 'threshold_z': '2732.456992493', 'outward_x': '-0.203812619', 'outward_z': '0.979009916', 'shell_width': '21.900089839', 'shell_depth': '8.492138019', 'ground_storey_height': '4.053282893', 'upper_storey_height': '3.292167615', 'storeys': '2', 'door_width': '2.974411240', 'door_height': '2.902612090', 'door_local_x': '0.000000000', 'door_local_z': '4.246069009', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=196
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
