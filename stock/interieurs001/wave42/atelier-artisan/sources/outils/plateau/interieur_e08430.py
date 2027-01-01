"""E08430 — Maison-atelier de préparation des tartelettes à couronne de crème ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E08430', 'entrance_id': '108430', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+11', 'plan_x': '-1197.700000000', 'plan_z': '3119.030000000', 'game_x': '1636.300048828', 'game_y': '0.219999999', 'game_z': '2901.030029297', 'angle_rad': '-0.082030474', 'sx': '1.179444474', 'sy': '0.998953998', 'sz': '0.942241360', 'threshold_x': '1636.695342789', 'threshold_z': '2905.838082886', 'outward_x': '0.081938508', 'outward_z': '0.996637387', 'shell_width': '19.625956045', 'shell_depth': '9.648551524', 'ground_storey_height': '3.824994859', 'upper_storey_height': '3.106746934', 'storeys': '2', 'door_width': '2.665544511', 'door_height': '2.739131863', 'door_local_x': '0.000000000', 'door_local_z': '4.824275762', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=297
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
