"""E09796 — Maison-atelier de montage des supports de linge et savon ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09796', 'entrance_id': '109796', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+12', 'plan_x': '1442.930000000', 'plan_z': '3322.090000000', 'game_x': '4276.930175781', 'game_y': '-0.026360000', 'game_z': '3104.090087891', 'angle_rad': '-2.823244609', 'sx': '1.373888916', 'sy': '1.020732760', 'sz': '1.240517253', 'threshold_x': '4278.918166656', 'threshold_z': '3098.057775879', 'outward_x': '0.312998037', 'outward_z': '-0.949753773', 'shell_width': '22.861511563', 'shell_depth': '12.702896666', 'ground_storey_height': '3.814478326', 'upper_storey_height': '3.174478885', 'storeys': '3', 'door_width': '3.104988950', 'door_height': '2.798849229', 'door_local_x': '0.000000000', 'door_local_z': '6.351448333', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=404
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
