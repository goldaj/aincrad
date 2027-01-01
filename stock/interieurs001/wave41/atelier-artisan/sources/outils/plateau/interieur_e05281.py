"""E05281 — Maison-atelier de montage des petites lampes à poignée d’anneau ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05281', 'entrance_id': '105281', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1602.060000000', 'plan_z': '2578.000000000', 'game_x': '4436.060058594', 'game_y': '0.889999986', 'game_z': '2360.000000000', 'angle_rad': '-2.908242131', 'sx': '1.393888903', 'sy': '1.003599405', 'sz': '1.005172394', 'threshold_x': '4437.250123672', 'threshold_z': '2354.993002014', 'outward_x': '0.231238529', 'outward_z': '-0.972897088', 'shell_width': '23.194311339', 'shell_depth': '10.292965311', 'ground_storey_height': '3.603925464', 'upper_storey_height': '3.121194150', 'storeys': '3', 'door_width': '3.150188920', 'door_height': '2.751869569', 'door_local_x': '0.000000000', 'door_local_z': '5.146482655', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
