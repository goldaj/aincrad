"""E06075 — Maison-atelier de glaçage de vases à triple bande ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E06075', 'entrance_id': '106075', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '637.220000000', 'plan_z': '2707.180000000', 'game_x': '3471.219970703', 'game_y': '0.729999959', 'game_z': '2489.179931641', 'angle_rad': '0.738972416', 'sx': '1.412777728', 'sy': '1.012711644', 'sz': '1.266379315', 'threshold_x': '3466.852903442', 'threshold_z': '2493.972550049', 'outward_x': '-0.673528717', 'outward_z': '0.739161056', 'shell_width': '23.508621387', 'shell_depth': '12.967724190', 'ground_storey_height': '4.082240638', 'upper_storey_height': '3.149533213', 'storeys': '2', 'door_width': '3.192877664', 'door_height': '2.776855328', 'door_local_x': '0.000000000', 'door_local_z': '6.483862095', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
