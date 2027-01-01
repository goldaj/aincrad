"""E08895 — Maison-atelier de montage des étuis de carnet à passant incliné ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E08895', 'entrance_id': '108895', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+11', 'plan_x': '1426.090000000', 'plan_z': '3191.990000000', 'game_x': '4260.089843750', 'game_y': '0.134039998', 'game_z': '2973.989990234', 'angle_rad': '-0.299847564', 'sx': '1.149444460', 'sy': '0.946133137', 'sz': '1.203448288', 'threshold_x': '4261.909840088', 'threshold_z': '2979.876721802', 'outward_x': '0.295374576', 'outward_z': '0.955381526', 'shell_width': '19.126755810', 'shell_depth': '12.323310467', 'ground_storey_height': '3.813862674', 'upper_storey_height': '2.942474055', 'storeys': '2', 'door_width': '2.597744479', 'door_height': '2.594297061', 'door_local_x': '0.000000000', 'door_local_z': '6.161655233', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
