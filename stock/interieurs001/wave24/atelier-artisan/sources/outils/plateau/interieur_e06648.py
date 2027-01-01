"""E06648 — Maison-atelier de rembourrage de petits coussins bordés ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E06648', 'entrance_id': '106648', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2260.770000000', 'plan_z': '2802.370000000', 'game_x': '573.229980469', 'game_y': '0.620000005', 'game_z': '2584.370117188', 'angle_rad': '0.386241363', 'sx': '0.998333347', 'sy': '1.046527624', 'sz': '1.124137922', 'threshold_x': '571.061797333', 'threshold_z': '2589.701697998', 'outward_x': '-0.376709340', 'outward_z': '0.926331514', 'shell_width': '16.612266898', 'shell_depth': '11.511172321', 'ground_storey_height': '3.758080698', 'upper_storey_height': '3.254700911', 'storeys': '3', 'door_width': '2.256233365', 'door_height': '2.869578745', 'door_local_x': '0.000000000', 'door_local_z': '5.755586160', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
