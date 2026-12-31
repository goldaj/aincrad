"""E07632 — Atelier des marques-pages à pompon ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07632', 'entrance_id': '107632', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-2045.260000000', 'plan_z': '2972.410000000', 'game_x': '788.739990234', 'game_y': '0.409999996', 'game_z': '2754.409912109', 'angle_rad': '0.048171090', 'sx': '1.047777739', 'sy': '1.077645898', 'sz': '1.232758610', 'threshold_x': '788.436065197', 'threshold_z': '2760.714314575', 'outward_x': '-0.048152462', 'outward_z': '0.998839997', 'shell_width': '17.435021576', 'shell_depth': '12.623448163', 'ground_storey_height': '4.027162720', 'upper_storey_height': '3.351478742', 'storeys': '3', 'door_width': '2.367977690', 'door_height': '2.954905052', 'door_local_x': '0.000000000', 'door_local_z': '6.311724081', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
