"""E06122 — Maison-atelier de plaques en relief à trois feuilles en éventail ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06122', 'entrance_id': '106122', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2082.160000000', 'plan_z': '2714.620000000', 'game_x': '751.840026855', 'game_y': '0.723519981', 'game_z': '2496.620117188', 'angle_rad': '2.882062190', 'sx': '0.708333351', 'sy': '0.976579487', 'sz': '1.190517254', 'threshold_x': '750.275771637', 'threshold_z': '2490.728801880', 'outward_x': '-0.256626768', 'outward_z': '-0.966510580', 'shell_width': '11.786666960', 'shell_depth': '12.190896676', 'ground_storey_height': '3.649477544', 'upper_storey_height': '3.037162206', 'storeys': '3', 'door_width': '1.600833373', 'door_height': '2.677780954', 'door_local_x': '0.000000000', 'door_local_z': '6.095448338', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
