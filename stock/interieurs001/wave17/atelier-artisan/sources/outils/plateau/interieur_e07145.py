"""E07145 — Atelier des enveloppes à protection de carton ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E07145', 'entrance_id': '107145', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-368.440000000', 'plan_z': '2888.550000000', 'game_x': '2465.560058594', 'game_y': '0.509999990', 'game_z': '2670.550048828', 'angle_rad': '0.304559964', 'sx': '1.329999961', 'sy': '0.943496704', 'sz': '0.996551737', 'threshold_x': '2464.030001068', 'threshold_z': '2675.417578735', 'outward_x': '-0.299873419', 'outward_z': '0.953979000', 'shell_width': '22.131199357', 'shell_depth': '10.204689790', 'ground_storey_height': '3.525847183', 'upper_storey_height': '2.934274750', 'storeys': '3', 'door_width': '3.005799913', 'door_height': '2.587067963', 'door_local_x': '0.000000000', 'door_local_z': '5.102344895', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
