"""E08499 — Atelier des petits pains torsadés ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08499', 'entrance_id': '108499', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2533.460000000', 'plan_z': '3130.590000000', 'game_x': '300.540008545', 'game_y': '0.209999993', 'game_z': '2912.590087891', 'angle_rad': '2.443111878', 'sx': '1.251111135', 'sy': '1.081551075', 'sz': '1.112068960', 'threshold_x': '296.878586731', 'threshold_z': '2908.229667053', 'outward_x': '-0.643054978', 'outward_z': '-0.765820015', 'shell_width': '20.818489295', 'shell_depth': '11.387586150', 'ground_storey_height': '4.041756367', 'upper_storey_height': '3.363623843', 'storeys': '3', 'door_width': '2.827511166', 'door_height': '2.965613048', 'door_local_x': '0.000000000', 'door_local_z': '5.693793075', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=258
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
