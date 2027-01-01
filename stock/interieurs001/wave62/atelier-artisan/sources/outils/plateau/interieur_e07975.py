"""E07975 — Maison-atelier de treillis à nervures en deux demi-ponts ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E07975', 'entrance_id': '107975', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2529.710000000', 'plan_z': '3038.690000000', 'game_x': '304.290008545', 'game_y': '0.319999993', 'game_z': '2820.689941406', 'angle_rad': '-0.737401597', 'sx': '0.892222228', 'sy': '1.014391541', 'sz': '1.118965507', 'threshold_x': '308.142067566', 'threshold_z': '2824.930727539', 'outward_x': '0.672366799', 'outward_z': '0.740218135', 'shell_width': '14.846577876', 'shell_depth': '11.458206793', 'ground_storey_height': '3.790781191', 'upper_storey_height': '3.154757694', 'storeys': '3', 'door_width': '2.016422236', 'door_height': '2.781461607', 'door_local_x': '0.000000000', 'door_local_z': '5.729103396', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=208
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
