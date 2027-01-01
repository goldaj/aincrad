"""E08791 — Maison-atelier de montage des petites boîtes de cuir à deux boucles ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08791', 'entrance_id': '108791', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-658.020000000', 'plan_z': '3176.230000000', 'game_x': '2175.979980469', 'game_y': '0.149999991', 'game_z': '2958.229980469', 'angle_rad': '-2.804744103', 'sx': '0.941111113', 'sy': '1.023596406', 'sz': '0.918103476', 'threshold_x': '2177.533626099', 'threshold_z': '2953.793464966', 'outward_x': '0.330514398', 'outward_z': '-0.943800950', 'shell_width': '15.660088913', 'shell_depth': '9.401379590', 'ground_storey_height': '3.919350639', 'upper_storey_height': '3.183384823', 'storeys': '2', 'door_width': '2.126911114', 'door_height': '2.806701345', 'door_local_x': '0.000000000', 'door_local_z': '4.700689795', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
