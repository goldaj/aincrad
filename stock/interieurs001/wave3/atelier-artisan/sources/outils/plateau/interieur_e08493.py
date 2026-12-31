"""E08493 — Vases à col tressé ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E08493', 'entrance_id': '108493', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+11', 'plan_x': '1417.680000000', 'plan_z': '3129.470000000', 'game_x': '4251.680175781', 'game_y': '0.209999993', 'game_z': '2911.469970703', 'angle_rad': '2.870892094', 'sx': '1.200555588', 'sy': '1.065652251', 'sz': '1.061206916', 'threshold_x': '4250.227254486', 'threshold_z': '2906.234454346', 'outward_x': '-0.267406550', 'outward_z': '-0.963583799', 'shell_width': '19.977244981', 'shell_depth': '10.866758821', 'ground_storey_height': '4.108089429', 'upper_storey_height': '3.314178501', 'storeys': '3', 'door_width': '2.230632282', 'door_height': '2.844225859', 'door_local_x': '0.000000000', 'door_local_z': '5.433379411', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
