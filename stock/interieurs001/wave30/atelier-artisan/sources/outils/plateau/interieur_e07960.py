"""E07960 — Maison-atelier de montage des petits supports de roses à tige ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E07960', 'entrance_id': '107960', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+11', 'plan_x': '2220.060000000', 'plan_z': '3034.300000000', 'game_x': '5054.060058594', 'game_y': '0.324799985', 'game_z': '2816.300048828', 'angle_rad': '2.637192507', 'sx': '1.316666639', 'sy': '1.140017509', 'sz': '1.240517228', 'threshold_x': '5050.990515442', 'threshold_z': '2810.739581299', 'outward_x': '-0.483282377', 'outward_z': '-0.875464530', 'shell_width': '21.909332869', 'shell_depth': '12.702896411', 'ground_storey_height': '4.093802876', 'upper_storey_height': '3.545454454', 'storeys': '3', 'door_width': '2.975666604', 'door_height': '3.125928011', 'door_local_x': '0.000000000', 'door_local_z': '6.351448205', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=171
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
