"""E08833 — Maison-atelier de figurines d’escargots à spirale sculptée ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E08833', 'entrance_id': '108833', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+21_+11', 'plan_x': '2616.130000000', 'plan_z': '3182.240000000', 'game_x': '5450.129882812', 'game_y': '0.149999991', 'game_z': '2964.239990234', 'angle_rad': '0.667937514', 'sx': '0.802222231', 'sy': '1.094212055', 'sz': '1.191379304', 'threshold_x': '5446.351823120', 'threshold_z': '2969.028996582', 'outward_x': '-0.619368046', 'outward_z': '0.785100773', 'shell_width': '13.348977930', 'shell_depth': '12.199724069', 'ground_storey_height': '3.929315490', 'upper_storey_height': '3.402999492', 'storeys': '3', 'door_width': '1.813022243', 'door_height': '3.000329455', 'door_local_x': '0.000000000', 'door_local_z': '6.099862034', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
