"""E06257 — Boîtes de premiers soins ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06257', 'entrance_id': '106257', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-626.930000000', 'plan_z': '2737.490000000', 'game_x': '2207.070068359', 'game_y': '0.692039967', 'game_z': '2519.489990234', 'angle_rad': '0.359886886', 'sx': '0.712222192', 'sy': '1.001810312', 'sz': '1.094827620', 'threshold_x': '2205.095982513', 'threshold_z': '2524.736399536', 'outward_x': '-0.352168368', 'outward_z': '0.935936665', 'shell_width': '11.851377273', 'shell_depth': '11.211034830', 'ground_storey_height': '4.038297369', 'upper_storey_height': '3.115630071', 'storeys': '2', 'door_width': '1.609622154', 'door_height': '2.746963876', 'door_local_x': '0.000000000', 'door_local_z': '5.605517415', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
