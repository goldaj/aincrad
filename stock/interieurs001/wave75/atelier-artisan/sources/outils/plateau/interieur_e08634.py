"""E08634 — Maison-atelier de porte-linges à tablette et deux arceaux ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08634', 'entrance_id': '108634', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-999.310000000', 'plan_z': '3151.140000000', 'game_x': '1834.689941406', 'game_y': '0.187439993', 'game_z': '2933.139892578', 'angle_rad': '-2.719048428', 'sx': '0.716666657', 'sy': '1.149833798', 'sz': '0.837931016', 'threshold_x': '1836.449279022', 'threshold_z': '2929.227015686', 'outward_x': '0.410082235', 'outward_z': '-0.912048552', 'shell_width': '11.925333173', 'shell_depth': '8.580413608', 'ground_storey_height': '4.129053170', 'upper_storey_height': '3.575983113', 'storeys': '3', 'door_width': '1.619666645', 'door_height': '3.152844275', 'door_local_x': '0.000000000', 'door_local_z': '4.290206804', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
