"""E09632 — Maison-atelier de montage des petits mobiles à perles en bois ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E09632', 'entrance_id': '109632', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+12', 'plan_x': '2519.930000000', 'plan_z': '3297.410000000', 'game_x': '5353.930175781', 'game_y': '0.000000000', 'game_z': '3079.409912109', 'angle_rad': '-2.547831643', 'sx': '1.211111146', 'sy': '1.040125132', 'sz': '0.936206883', 'threshold_x': '5356.611986389', 'threshold_z': '3075.436956482', 'outward_x': '0.559482258', 'outward_z': '-0.828842327', 'shell_width': '20.152889471', 'shell_depth': '9.586758483', 'ground_storey_height': '4.192744406', 'upper_storey_height': '3.234789159', 'storeys': '2', 'door_width': '2.737111190', 'door_height': '2.852023111', 'door_local_x': '0.000000000', 'door_local_z': '4.793379242', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
