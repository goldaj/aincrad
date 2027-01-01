"""E08568 — Maison-atelier de sculpture des petits poissons à nageoires arquées ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08568', 'entrance_id': '108568', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2101.340000000', 'plan_z': '3141.130000000', 'game_x': '4935.339843750', 'game_y': '0.199999988', 'game_z': '2923.129882812', 'angle_rad': '2.719921106', 'sx': '0.923888904', 'sy': '0.977274179', 'sz': '1.036206914', 'threshold_x': '4933.168425446', 'threshold_z': '2918.289222412', 'outward_x': '-0.409286154', 'outward_z': '-0.912406074', 'shell_width': '15.373511361', 'shell_depth': '10.610758798', 'ground_storey_height': '3.741982833', 'upper_storey_height': '3.039322698', 'storeys': '2', 'door_width': '2.087988923', 'door_height': '2.679685800', 'door_local_x': '0.000000000', 'door_local_z': '5.305379399', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=285
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
