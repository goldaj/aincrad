"""E05888 — Maison-atelier de pots à bouche évasée et épaule en anneau ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05888', 'entrance_id': '105888', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1685.760000000', 'plan_z': '2677.210000000', 'game_x': '1148.239990234', 'game_y': '0.769999981', 'game_z': '2459.209960938', 'angle_rad': '-2.527934883', 'sx': '1.277777749', 'sy': '1.067355871', 'sz': '1.103448269', 'threshold_x': '1151.493410339', 'threshold_z': '2454.591101685', 'outward_x': '0.575861705', 'outward_z': '-0.817547122', 'shell_width': '21.262221749', 'shell_depth': '11.299310276', 'ground_storey_height': '4.086905631', 'upper_storey_height': '3.319476759', 'storeys': '2', 'door_width': '2.887777713', 'door_height': '2.926689799', 'door_local_x': '0.000000000', 'door_local_z': '5.649655138', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
