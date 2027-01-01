"""E07190 — Maison-atelier de montage des rouleaux de tissu sur socle ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E07190', 'entrance_id': '107190', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1909.890000000', 'plan_z': '2896.570000000', 'game_x': '924.109985352', 'game_y': '0.500000000', 'game_z': '2678.570068359', 'angle_rad': '0.691150412', 'sx': '0.954444437', 'sy': '0.937781930', 'sz': '0.926724123', 'threshold_x': '921.085518494', 'threshold_z': '2682.226020813', 'outward_x': '-0.637424011', 'outward_z': '0.770513225', 'shell_width': '15.881955429', 'shell_depth': '9.489655024', 'ground_storey_height': '3.780198960', 'upper_storey_height': '2.916501802', 'storeys': '2', 'door_width': '2.157044427', 'door_height': '2.571398052', 'door_local_x': '0.000000000', 'door_local_z': '4.744827512', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
