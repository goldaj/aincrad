"""E05302 — Maison-atelier de montage de petits tirants à deux rosaces ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05302', 'entrance_id': '105302', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+09', 'plan_x': '-1624.480000000', 'plan_z': '2581.430000000', 'game_x': '1209.520019531', 'game_y': '0.889999986', 'game_z': '2363.429931641', 'angle_rad': '0.619068318', 'sx': '1.437222206', 'sy': '1.014100313', 'sz': '1.133620676', 'threshold_x': '1206.152014160', 'threshold_z': '2368.156934509', 'outward_x': '-0.580276632', 'outward_z': '0.814419444', 'shell_width': '23.915377500', 'shell_depth': '11.608275720', 'ground_storey_height': '3.789692870', 'upper_storey_height': '3.153851974', 'storeys': '3', 'door_width': '3.248122185', 'door_height': '2.780663059', 'door_local_x': '0.000000000', 'door_local_z': '5.804137860', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
