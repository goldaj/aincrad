"""E09778 — Maison-atelier de plateaux avec coupe et pain à deux sillons ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E09778', 'entrance_id': '109778', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+12', 'plan_x': '981.670000000', 'plan_z': '3319.790000000', 'game_x': '3815.669921875', 'game_y': '-0.020000000', 'game_z': '3101.790039062', 'angle_rad': '2.559874399', 'sx': '0.945555554', 'sy': '1.019334316', 'sz': '1.031896554', 'threshold_x': '3812.766952209', 'threshold_z': '3097.375728760', 'outward_x': '-0.549460383', 'outward_z': '-0.835519771', 'shell_width': '15.734044423', 'shell_depth': '10.566620714', 'ground_storey_height': '3.660429530', 'upper_storey_height': '3.170129724', 'storeys': '3', 'door_width': '2.136955553', 'door_height': '2.795014695', 'door_local_x': '0.000000000', 'door_local_z': '5.283310357', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=386
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
