"""E07125 — Maison-atelier de cahiers à double bande transversale et cachet ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07125', 'entrance_id': '107125', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1861.010000000', 'plan_z': '2885.740000000', 'game_x': '972.989990234', 'game_y': '0.509999990', 'game_z': '2667.739990234', 'angle_rad': '0.580496507', 'sx': '0.697777777', 'sy': '1.027559400', 'sz': '1.202586268', 'threshold_x': '969.613117676', 'threshold_z': '2672.888616943', 'outward_x': '-0.548439179', 'outward_z': '0.836190449', 'shell_width': '11.611022215', 'shell_depth': '12.314483386', 'ground_storey_height': '3.839989476', 'upper_storey_height': '3.195709733', 'storeys': '3', 'door_width': '1.576977777', 'door_height': '2.817567874', 'door_local_x': '0.000000000', 'door_local_z': '6.157241693', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
