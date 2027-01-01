"""E07993 — Maison-atelier de pains ovales à trois entailles courtes ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E07993', 'entrance_id': '107993', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2279.960000000', 'plan_z': '3042.520000000', 'game_x': '554.039978027', 'game_y': '0.319999993', 'game_z': '2824.520019531', 'angle_rad': '-0.020420354', 'sx': '1.146111067', 'sy': '1.044741869', 'sz': '1.041379368', 'threshold_x': '554.148848963', 'threshold_z': '2829.850770264', 'outward_x': '0.020418934', 'outward_z': '0.999791512', 'shell_width': '19.071288150', 'shell_depth': '10.663724725', 'ground_storey_height': '4.000316616', 'upper_storey_height': '3.249147213', 'storeys': '2', 'door_width': '2.590211011', 'door_height': '2.864682205', 'door_local_x': '0.000000000', 'door_local_z': '5.331862362', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=237
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
