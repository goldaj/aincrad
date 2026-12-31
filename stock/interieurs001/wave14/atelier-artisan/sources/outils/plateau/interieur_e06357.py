"""E06357 — Atelier des coussins brodés à bord roulé ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06357', 'entrance_id': '106357', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+09', 'plan_x': '591.120000000', 'plan_z': '2753.300000000', 'game_x': '3425.120117188', 'game_y': '0.678799987', 'game_z': '2535.300048828', 'angle_rad': '0.691150407', 'sx': '1.346666665', 'sy': '1.100409746', 'sz': '0.935344826', 'threshold_x': '3422.067515564', 'threshold_z': '2538.990010071', 'outward_x': '-0.637424008', 'outward_z': '0.770513228', 'shell_width': '22.408533297', 'shell_depth': '9.577931018', 'ground_storey_height': '3.951571398', 'upper_storey_height': '3.422274311', 'storeys': '3', 'door_width': '3.043466662', 'door_height': '3.017323524', 'door_local_x': '0.000000000', 'door_local_z': '4.788965509', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
