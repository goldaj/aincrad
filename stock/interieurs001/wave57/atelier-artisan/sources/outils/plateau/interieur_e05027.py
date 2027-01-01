"""E05027 — Maison-atelier de montage de petits bancs à dossier ajouré ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05027', 'entrance_id': '105027', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+09', 'plan_x': '-1018.780000000', 'plan_z': '2539.630000000', 'game_x': '1815.219970703', 'game_y': '0.939999998', 'game_z': '2321.629882812', 'angle_rad': '-0.656592848', 'sx': '1.407222236', 'sy': '1.038303137', 'sz': '1.001724137', 'threshold_x': '1818.350718384', 'threshold_z': '2325.692307129', 'outward_x': '0.610421675', 'outward_z': '0.792076624', 'shell_width': '23.416178004', 'shell_depth': '10.257655164', 'ground_storey_height': '3.880138822', 'upper_storey_height': '3.229122756', 'storeys': '3', 'door_width': '3.180322253', 'door_height': '2.847027201', 'door_local_x': '0.000000000', 'door_local_z': '5.128827582', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
