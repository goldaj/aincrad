"""E07052 — Maison-atelier de tressage des rubans à boucle ondulée ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E07052', 'entrance_id': '107052', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1314.530000000', 'plan_z': '2871.370000000', 'game_x': '4148.529785156', 'game_y': '0.529999971', 'game_z': '2653.370117188', 'angle_rad': '2.953271618', 'sx': '1.266666618', 'sy': '0.962057650', 'sz': '1.121551701', 'threshold_x': '4147.454761505', 'threshold_z': '2647.729297485', 'outward_x': '-0.187209879', 'outward_z': '-0.982319938', 'shell_width': '21.077332531', 'shell_depth': '11.484689419', 'ground_storey_height': '3.595209438', 'upper_storey_height': '2.991999292', 'storeys': '3', 'door_width': '2.862666558', 'door_height': '2.637962077', 'door_local_x': '0.000000000', 'door_local_z': '5.742344709', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=189
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
