"""E05568 — Maison-atelier de petits vases à épaule ovale et double filet ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05568', 'entrance_id': '105568', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1632.160000000', 'plan_z': '2623.940000000', 'game_x': '4466.160156250', 'game_y': '0.836239994', 'game_z': '2405.939941406', 'angle_rad': '-2.880316848', 'sx': '1.137222205', 'sy': '1.110202193', 'sz': '0.902586228', 'threshold_x': '4467.353884125', 'threshold_z': '2401.475539246', 'outward_x': '0.258313268', 'outward_z': '-0.966061207', 'shell_width': '18.923377493', 'shell_depth': '9.242482976', 'ground_storey_height': '4.148825596', 'upper_storey_height': '3.452728821', 'storeys': '3', 'door_width': '2.570122184', 'door_height': '3.044174414', 'door_local_x': '0.000000000', 'door_local_z': '4.621241488', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
