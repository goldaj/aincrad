"""E05630 — Vannerie des saules ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05630', 'entrance_id': '105630', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+09', 'plan_x': '385.560000000', 'plan_z': '2634.110000000', 'game_x': '3219.560058594', 'game_y': '0.825559974', 'game_z': '2416.110107422', 'angle_rad': '-2.418851794', 'sx': '1.411666678', 'sy': '1.026483536', 'sz': '0.961206889', 'threshold_x': '3222.815269470', 'threshold_z': '2412.419094543', 'outward_x': '0.661442787', 'outward_z': '-0.749995626', 'shell_width': '23.490133521', 'shell_depth': '9.842758540', 'ground_storey_height': '3.835968973', 'upper_storey_height': '3.192363796', 'storeys': '3', 'door_width': '3.190366692', 'door_height': '2.814617855', 'door_local_x': '0.000000000', 'door_local_z': '4.921379270', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=37
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
