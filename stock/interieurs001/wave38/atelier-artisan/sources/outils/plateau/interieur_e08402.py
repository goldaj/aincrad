"""E08402 — Maison-atelier de présentation des petits bols de fruits séchés ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08402', 'entrance_id': '108402', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1915.780000000', 'plan_z': '3113.930000000', 'game_x': '4749.779785156', 'game_y': '0.229999989', 'game_z': '2895.929931641', 'angle_rad': '-2.683967317', 'sx': '1.283333357', 'sy': '1.031944871', 'sz': '1.148275873', 'threshold_x': '4752.377315369', 'threshold_z': '2890.655701294', 'outward_x': '0.441819034', 'outward_z': '-0.897104197', 'shell_width': '21.354667057', 'shell_depth': '11.758344944', 'ground_storey_height': '3.856377983', 'upper_storey_height': '3.209348549', 'storeys': '3', 'door_width': '2.900333386', 'door_height': '2.829592836', 'door_local_x': '0.000000000', 'door_local_z': '5.879172472', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
