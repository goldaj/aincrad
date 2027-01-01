"""E09928 — Maison-atelier de maquettes de pontons à deux piliers et rampe oblique ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E09928', 'entrance_id': '109928', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+12', 'plan_x': '-1462.170000000', 'plan_z': '3343.830000000', 'game_x': '1371.829956055', 'game_y': '-0.053319998', 'game_z': '3125.830078125', 'angle_rad': '-0.334405086', 'sx': '0.996111120', 'sy': '1.050829053', 'sz': '0.962068969', 'threshold_x': '1373.446637115', 'threshold_z': '3130.483010559', 'outward_x': '0.328207269', 'outward_z': '0.944605732', 'shell_width': '16.575289043', 'shell_depth': '9.851586246', 'ground_storey_height': '3.773527129', 'upper_storey_height': '3.268078355', 'storeys': '3', 'door_width': '2.251211132', 'door_height': '2.881373263', 'door_local_x': '0.000000000', 'door_local_z': '4.925793123', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=353
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
