"""E06214 — Maison-atelier de vases à trois petits pontets ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06214', 'entrance_id': '106214', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+09', 'plan_x': '1596.110000000', 'plan_z': '2729.760000000', 'game_x': '4430.109863281', 'game_y': '0.709999979', 'game_z': '2511.760009766', 'angle_rad': '0.277158286', 'sx': '1.283333361', 'sy': '1.070522308', 'sz': '0.943965528', 'threshold_x': '4428.787412720', 'threshold_z': '2516.408666992', 'outward_x': '-0.273623491', 'outward_z': '0.961836881', 'shell_width': '21.354667132', 'shell_depth': '9.666207012', 'ground_storey_height': '3.844245609', 'upper_storey_height': '3.329324379', 'storeys': '3', 'door_width': '2.900333397', 'door_height': '2.935372169', 'door_local_x': '0.000000000', 'door_local_z': '4.833103506', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
