"""E05495 — Maison-atelier de coffrets à couvercle à quatre pastilles ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05495', 'entrance_id': '105495', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1563.780000000', 'plan_z': '2613.110000000', 'game_x': '1270.219970703', 'game_y': '0.849999964', 'game_z': '2395.110107422', 'angle_rad': '0.450818572', 'sx': '1.112222182', 'sy': '0.924320221', 'sz': '1.169827556', 'threshold_x': '1267.610323486', 'threshold_z': '2400.501216431', 'outward_x': '-0.435702469', 'outward_z': '0.900090750', 'shell_width': '18.507377106', 'shell_depth': '11.979034175', 'ground_storey_height': '3.319233913', 'upper_storey_height': '2.874635887', 'storeys': '3', 'door_width': '2.513622131', 'door_height': '2.534486046', 'door_local_x': '0.000000000', 'door_local_z': '5.989517087', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
