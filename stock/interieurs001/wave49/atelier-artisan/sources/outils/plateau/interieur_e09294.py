"""E09294 — Maison-atelier de montage des plateaux de repas avec deux fruits et petit pot ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E09294', 'entrance_id': '109294', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1641.980000000', 'plan_z': '3250.230000000', 'game_x': '4475.979980469', 'game_y': '0.059999999', 'game_z': '3032.229980469', 'angle_rad': '0.487295929', 'sx': '1.037777782', 'sy': '1.026920199', 'sz': '1.141379360', 'threshold_x': '4473.243660583', 'threshold_z': '3037.393630371', 'outward_x': '-0.468238280', 'outward_z': '0.883602237', 'shell_width': '17.268622298', 'shell_depth': '11.687724642', 'ground_storey_height': '3.687670436', 'upper_storey_height': '3.193721820', 'storeys': '3', 'door_width': '2.345377788', 'door_height': '2.815815187', 'door_local_x': '0.000000000', 'door_local_z': '5.843862321', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=387
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
