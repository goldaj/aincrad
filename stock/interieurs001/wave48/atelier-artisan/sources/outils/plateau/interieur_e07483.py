"""E07483 — Maison-atelier de préparation des plis à rabats et ficelle ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07483', 'entrance_id': '107483', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+10', 'plan_x': '-919.060000000', 'plan_z': '2945.370000000', 'game_x': '1914.939941406', 'game_y': '0.439999998', 'game_z': '2727.370117188', 'angle_rad': '-0.436157799', 'sx': '1.112777743', 'sy': '0.991928577', 'sz': '0.837931058', 'threshold_x': '1916.752382507', 'threshold_z': '2731.258681641', 'outward_x': '0.422460092', 'outward_z': '0.906381526', 'shell_width': '18.516621642', 'shell_depth': '8.580414035', 'ground_storey_height': '3.798094523', 'upper_storey_height': '3.084897876', 'storeys': '2', 'door_width': '2.514877699', 'door_height': '2.719868159', 'door_local_x': '0.000000000', 'door_local_z': '4.290207017', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=157
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
