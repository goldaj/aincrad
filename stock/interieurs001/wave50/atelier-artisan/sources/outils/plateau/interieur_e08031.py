"""E08031 — Maison-atelier de préparation des petits pains à quatre entailles ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E08031', 'entrance_id': '108031', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+11', 'plan_x': '1192.320000000', 'plan_z': '3048.210000000', 'game_x': '4026.320068359', 'game_y': '0.310000002', 'game_z': '2830.209960938', 'angle_rad': '3.004584309', 'sx': '1.055000057', 'sy': '1.077691436', 'sz': '1.179310307', 'threshold_x': '4025.495388260', 'threshold_z': '2824.228474731', 'outward_x': '-0.136580110', 'outward_z': '-0.990629029', 'shell_width': '17.555200955', 'shell_depth': '12.076137545', 'ground_storey_height': '4.027332896', 'upper_storey_height': '3.351620365', 'storeys': '3', 'door_width': '2.384300130', 'door_height': '2.955029917', 'door_local_x': '0.000000000', 'door_local_z': '6.038068772', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
