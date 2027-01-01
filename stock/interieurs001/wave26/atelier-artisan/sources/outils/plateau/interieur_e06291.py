"""E06291 — Maison-atelier de décoration de petits bols à deux étages ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E06291', 'entrance_id': '106291', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1097.850000000', 'plan_z': '2743.200000000', 'game_x': '3931.850097656', 'game_y': '0.689199984', 'game_z': '2525.199951172', 'angle_rad': '3.015056280', 'sx': '1.323888864', 'sy': '1.050756097', 'sz': '0.856896553', 'threshold_x': '3931.296423607', 'threshold_z': '2520.847717590', 'outward_x': '-0.126198972', 'outward_z': '-0.992004949', 'shell_width': '22.029510691', 'shell_depth': '8.774620699', 'ground_storey_height': '3.926675534', 'upper_storey_height': '3.267851461', 'storeys': '3', 'door_width': '2.991988832', 'door_height': '2.881173218', 'door_local_x': '0.000000000', 'door_local_z': '4.387310349', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=171
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
