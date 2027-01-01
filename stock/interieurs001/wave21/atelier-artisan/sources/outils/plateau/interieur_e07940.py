"""E07940 — Maison-atelier de tri et séchage des herbes ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E07940', 'entrance_id': '107940', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+10', 'plan_x': '697.220000000', 'plan_z': '3031.470000000', 'game_x': '3531.219970703', 'game_y': '0.329999983', 'game_z': '2813.469970703', 'angle_rad': '2.999871918', 'sx': '1.147222186', 'sy': '1.095398545', 'sz': '0.910344856', 'threshold_x': '3530.561624222', 'threshold_z': '2808.855733948', 'outward_x': '-0.141246807', 'outward_z': '-0.989974414', 'shell_width': '19.089777171', 'shell_depth': '9.321931329', 'ground_storey_height': '4.093504364', 'upper_storey_height': '3.406689476', 'storeys': '3', 'door_width': '2.592722140', 'door_height': '3.003582811', 'door_local_x': '0.000000000', 'door_local_z': '4.660965664', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
