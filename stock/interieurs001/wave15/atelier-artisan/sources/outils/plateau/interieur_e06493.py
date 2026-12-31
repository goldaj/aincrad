"""E06493 — Atelier des petites nappes à angle brodé ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06493', 'entrance_id': '106493', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1626.980000000', 'plan_z': '2776.750000000', 'game_x': '4460.979980469', 'game_y': '0.644999981', 'game_z': '2558.750000000', 'angle_rad': '0.205250715', 'sx': '1.016666676', 'sy': '1.081258416', 'sz': '1.176724166', 'threshold_x': '4459.752044525', 'threshold_z': '2564.648366089', 'outward_x': '-0.203812619', 'outward_z': '0.979009916', 'shell_width': '16.917333488', 'shell_depth': '12.049655464', 'ground_storey_height': '4.040662701', 'upper_storey_height': '3.362713674', 'storeys': '3', 'door_width': '2.297666688', 'door_height': '2.964810577', 'door_local_x': '0.000000000', 'door_local_z': '6.024827732', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
