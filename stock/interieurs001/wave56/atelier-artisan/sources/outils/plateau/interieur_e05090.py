"""E05090 — Maison-atelier de supports d’anneaux à base évasée ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05090', 'entrance_id': '105090', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1405.570000000', 'plan_z': '2548.140000000', 'game_x': '4239.569824219', 'game_y': '0.930000007', 'game_z': '2330.139892578', 'angle_rad': '2.974041043', 'sx': '1.310555564', 'sy': '1.098775625', 'sz': '1.212068950', 'threshold_x': '4238.534891891', 'threshold_z': '2324.021005249', 'outward_x': '-0.166768749', 'outward_z': '-0.985996037', 'shell_width': '21.807644585', 'shell_depth': '12.411586050', 'ground_storey_height': '3.945703270', 'upper_storey_height': '3.417192194', 'storeys': '3', 'door_width': '2.961855575', 'door_height': '3.012842764', 'door_local_x': '0.000000000', 'door_local_z': '6.205793025', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
