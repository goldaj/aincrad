"""E05947 — Maison-atelier de montage des soucoupes à pied élancé ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05947', 'entrance_id': '105947', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+09', 'plan_x': '-868.480000000', 'plan_z': '2686.600000000', 'game_x': '1965.520019531', 'game_y': '0.759999990', 'game_z': '2468.600097656', 'angle_rad': '-2.747846395', 'sx': '1.033888911', 'sy': '1.002456903', 'sz': '1.096551689', 'threshold_x': '1967.673966827', 'threshold_z': '2463.415372314', 'outward_x': '0.383650688', 'outward_z': '-0.923478289', 'shell_width': '17.203911483', 'shell_depth': '11.228689296', 'ground_storey_height': '3.746181448', 'upper_storey_height': '3.117640970', 'storeys': '3', 'door_width': '2.336588939', 'door_height': '2.748736829', 'door_local_x': '0.000000000', 'door_local_z': '5.614344648', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=107
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
