"""E05420 — Maison-atelier de fabrication des petites caisses à séparation diagonale ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E05420', 'entrance_id': '105420', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+10_+09', 'plan_x': '-191.450000000', 'plan_z': '2600.390000000', 'game_x': '2642.550048828', 'game_y': '0.870000005', 'game_z': '2382.389892578', 'angle_rad': '0.660781658', 'sx': '1.269444445', 'sy': '1.061130762', 'sz': '1.266379319', 'threshold_x': '2638.570681152', 'threshold_z': '2387.508984375', 'outward_x': '-0.613734169', 'outward_z': '0.789512742', 'shell_width': '21.123555570', 'shell_depth': '12.967724230', 'ground_storey_height': '3.810520567', 'upper_storey_height': '3.300116670', 'storeys': '3', 'door_width': '2.868944446', 'door_height': '2.909620550', 'door_local_x': '0.000000000', 'door_local_z': '6.483862115', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=96
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
