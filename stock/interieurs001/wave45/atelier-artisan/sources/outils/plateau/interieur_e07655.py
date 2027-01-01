"""E07655 — Maison-atelier de montage des petits supports de vases à jambes en S ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E07655', 'entrance_id': '107655', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+10', 'plan_x': '-1050.450000000', 'plan_z': '2977.000000000', 'game_x': '1783.550048828', 'game_y': '0.399999976', 'game_z': '2759.000000000', 'angle_rad': '-0.402298408', 'sx': '1.232777730', 'sy': '0.964911103', 'sz': '1.177586237', 'threshold_x': '1785.910703430', 'threshold_z': '2764.547888184', 'outward_x': '0.391534286', 'outward_z': '0.920163520', 'shell_width': '20.513421420', 'shell_depth': '12.058483063', 'ground_storey_height': '3.694644614', 'upper_storey_height': '3.000873531', 'storeys': '2', 'door_width': '2.786077669', 'door_height': '2.645786245', 'door_local_x': '0.000000000', 'door_local_z': '6.029241532', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=254
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
