"""E08890 — Atelier des figurines de petits canards sculptés ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E08890', 'entrance_id': '108890', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2420.400000000', 'plan_z': '3191.540000000', 'game_x': '413.600006104', 'game_y': '0.135839999', 'game_z': '2973.540039062', 'angle_rad': '-2.800206266', 'sx': '1.175555613', 'sy': '0.964481533', 'sz': '0.877586226', 'threshold_x': '415.104315491', 'threshold_z': '2969.306096191', 'outward_x': '0.334793795', 'outward_z': '-0.942291417', 'shell_width': '19.561245394', 'shell_depth': '8.986482953', 'ground_storey_height': '3.887825058', 'upper_storey_height': '2.999537566', 'storeys': '2', 'door_width': '2.656755685', 'door_height': '2.644608362', 'door_local_x': '0.000000000', 'door_local_z': '4.493241477', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=327
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
