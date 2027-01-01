"""E09246 — Maison-atelier de montage de petites boîtes à linge à deux séparations ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E09246', 'entrance_id': '109246', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '977.420000000', 'plan_z': '3242.560000000', 'game_x': '3811.419921875', 'game_y': '0.070000000', 'game_z': '3024.560058594', 'angle_rad': '2.623404384', 'sx': '0.829999982', 'sy': '0.964245260', 'sz': '1.015517260', 'threshold_x': '3808.844598389', 'threshold_z': '3020.043204346', 'outward_x': '-0.495307069', 'outward_z': '-0.868717968', 'shell_width': '13.811199700', 'shell_depth': '10.398896741', 'ground_storey_height': '3.692095100', 'upper_storey_height': '2.998802758', 'storeys': '2', 'door_width': '1.875799959', 'door_height': '2.643960502', 'door_local_x': '0.000000000', 'door_local_z': '5.199448370', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=328
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
