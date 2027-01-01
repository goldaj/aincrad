"""E08832 — Maison-atelier de garniture des petits plats cuits ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E08832', 'entrance_id': '108832', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+11', 'plan_x': '1715.930000000', 'plan_z': '3182.230000000', 'game_x': '4549.930175781', 'game_y': '0.149999991', 'game_z': '2964.229980469', 'angle_rad': '0.389906563', 'sx': '1.402222259', 'sy': '0.943249702', 'sz': '1.020689651', 'threshold_x': '4547.943789063', 'threshold_z': '2969.063677063', 'outward_x': '-0.380101993', 'outward_z': '0.924944579', 'shell_width': '23.332978392', 'shell_depth': '10.451862028', 'ground_storey_height': '3.611703111', 'upper_storey_height': '2.933506575', 'storeys': '2', 'door_width': '3.169022306', 'door_height': '2.586390684', 'door_local_x': '0.000000000', 'door_local_z': '5.225931014', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=225
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
