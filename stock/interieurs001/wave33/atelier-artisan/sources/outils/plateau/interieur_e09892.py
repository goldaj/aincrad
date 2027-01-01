"""E09892 — Maison-atelier de montage des plateaux de repas avec coupe et cuillère ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09892', 'entrance_id': '109892', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+12', 'plan_x': '2207.530000000', 'plan_z': '3338.170000000', 'game_x': '5041.529785156', 'game_y': '-0.049999997', 'game_z': '3120.169921875', 'angle_rad': '2.639286859', 'sx': '1.142777764', 'sy': '1.037287354', 'sz': '1.038793117', 'threshold_x': '5038.969147034', 'threshold_z': '3115.508284912', 'outward_x': '-0.481447787', 'outward_z': '-0.876474773', 'shell_width': '19.015822001', 'shell_depth': '10.637241516', 'ground_storey_height': '4.181305326', 'upper_storey_height': '3.225963672', 'storeys': '2', 'door_width': '2.582677748', 'door_height': '2.844241926', 'door_local_x': '0.000000000', 'door_local_z': '5.318620758', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=414
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
