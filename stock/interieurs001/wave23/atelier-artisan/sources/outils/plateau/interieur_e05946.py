"""E05946 — Maison-atelier de préparation des coupelles à double motif ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05946', 'entrance_id': '105946', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1465.650000000', 'plan_z': '2686.380000000', 'game_x': '1368.349975586', 'game_y': '0.759999990', 'game_z': '2468.379882812', 'angle_rad': '0.367217264', 'sx': '1.003333342', 'sy': '1.079058409', 'sz': '1.093965569', 'threshold_x': '1366.339069519', 'threshold_z': '2473.607561035', 'outward_x': '-0.359019614', 'outward_z': '0.933330015', 'shell_width': '16.695466819', 'shell_depth': '11.202207427', 'ground_storey_height': '3.874898746', 'upper_storey_height': '3.355871651', 'storeys': '3', 'door_width': '2.267533354', 'door_height': '2.958778157', 'door_local_x': '0.000000000', 'door_local_z': '5.601103714', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
