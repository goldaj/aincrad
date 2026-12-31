"""E08900 — Soupières des foyers ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08900', 'entrance_id': '108900', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1959.990000000', 'plan_z': '3192.510000000', 'game_x': '874.010009766', 'game_y': '0.131959990', 'game_z': '2974.510009766', 'angle_rad': '-0.543321002', 'sx': '1.045555591', 'sy': '1.087795734', 'sz': '0.956896523', 'threshold_x': '876.542863007', 'threshold_z': '2978.703802185', 'outward_x': '0.516981604', 'outward_z': '0.855996508', 'shell_width': '17.398045029', 'shell_depth': '9.798620392', 'ground_storey_height': '4.065092659', 'upper_storey_height': '3.383044734', 'storeys': '3', 'door_width': '2.362955635', 'door_height': '2.982735904', 'door_local_x': '0.000000000', 'door_local_z': '4.899310196', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
