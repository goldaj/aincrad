"""E05783 — Maison-atelier de plaques en relief à trois ovales en ligne ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05783', 'entrance_id': '105783', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-679.550000000', 'plan_z': '2660.590000000', 'game_x': '2154.449951172', 'game_y': '0.789999962', 'game_z': '2442.590087891', 'angle_rad': '0.391477335', 'sx': '1.056111126', 'sy': '1.045147657', 'sz': '1.106034520', 'threshold_x': '2152.289248047', 'threshold_z': '2447.824566040', 'outward_x': '-0.381554400', 'outward_z': '0.924346385', 'shell_width': '17.573689133', 'shell_depth': '11.325793481', 'ground_storey_height': '3.753125238', 'upper_storey_height': '3.250409214', 'storeys': '3', 'door_width': '2.386811144', 'door_height': '2.865794877', 'door_local_x': '0.000000000', 'door_local_z': '5.662896740', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
