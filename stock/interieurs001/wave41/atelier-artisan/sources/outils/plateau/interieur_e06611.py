"""E06611 — Maison-atelier de montage des carnets à page étagée ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E06611', 'entrance_id': '106611', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1931.840000000', 'plan_z': '2795.790000000', 'game_x': '4765.839843750', 'game_y': '0.620000005', 'game_z': '2577.790039062', 'angle_rad': '-2.863212635', 'sx': '1.372222223', 'sy': '1.057999492', 'sz': '1.138793153', 'threshold_x': '4767.442088928', 'threshold_z': '2572.183886108', 'outward_x': '0.274798395', 'outward_z': '-0.961501868', 'shell_width': '22.833777790', 'shell_depth': '11.661241882', 'ground_storey_height': '3.953744100', 'upper_storey_height': '3.290378419', 'storeys': '3', 'door_width': '3.101222224', 'door_height': '2.901034606', 'door_local_x': '0.000000000', 'door_local_z': '5.830620941', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
