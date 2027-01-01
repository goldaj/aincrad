"""E05666 — Maison-atelier de glaçage de vases à rebord épaissi ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05666', 'entrance_id': '105666', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1391.880000000', 'plan_z': '2640.460000000', 'game_x': '4225.879882812', 'game_y': '0.819999993', 'game_z': '2422.459960938', 'angle_rad': '-0.183957688', 'sx': '1.119444499', 'sy': '0.978240848', 'sz': '1.254310327', 'threshold_x': '4227.054619980', 'threshold_z': '2428.773673096', 'outward_x': '0.182921907', 'outward_z': '0.983127446', 'shell_width': '18.627556468', 'shell_depth': '12.844137749', 'ground_storey_height': '3.745684205', 'upper_storey_height': '3.042329036', 'storeys': '2', 'door_width': '2.529944568', 'door_height': '2.682336404', 'door_local_x': '0.000000000', 'door_local_z': '6.422068875', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
