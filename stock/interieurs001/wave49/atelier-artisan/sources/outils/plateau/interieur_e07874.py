"""E07874 — Maison-atelier de préparation des pots à feuilles longues inclinées ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07874', 'entrance_id': '107874', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1689.230000000', 'plan_z': '3019.860000000', 'game_x': '1144.770019531', 'game_y': '0.349999994', 'game_z': '2801.860107422', 'angle_rad': '-2.473131573', 'sx': '0.695555565', 'sy': '1.141980290', 'sz': '0.987068979', 'threshold_x': '1147.902254639', 'threshold_z': '2797.894010010', 'outward_x': '0.619779014', 'outward_z': '-0.784776385', 'shell_width': '11.574044605', 'shell_depth': '10.107586349', 'ground_storey_height': '4.100851223', 'upper_storey_height': '3.551558703', 'storeys': '3', 'door_width': '1.571955577', 'door_height': '3.131309956', 'door_local_x': '0.000000000', 'door_local_z': '5.053793174', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
