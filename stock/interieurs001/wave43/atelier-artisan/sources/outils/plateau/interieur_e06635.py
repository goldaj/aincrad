"""E06635 — Maison-atelier de montage des petits cadres à bobine suspendue ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06635', 'entrance_id': '106635', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+10', 'plan_x': '613.130000000', 'plan_z': '2799.960000000', 'game_x': '3447.129882812', 'game_y': '0.620000005', 'game_z': '2581.959960938', 'angle_rad': '0.658687277', 'sx': '1.364444409', 'sy': '0.983146727', 'sz': '1.103448275', 'threshold_x': '3443.671846008', 'threshold_z': '2586.427687988', 'outward_x': '-0.612079283', 'outward_z': '0.790796403', 'shell_width': '22.704354970', 'shell_depth': '11.299310340', 'ground_storey_height': '3.530479897', 'upper_storey_height': '3.057586321', 'storeys': '3', 'door_width': '3.083644365', 'door_height': '2.695788326', 'door_local_x': '0.000000000', 'door_local_z': '5.649655170', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=149
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
