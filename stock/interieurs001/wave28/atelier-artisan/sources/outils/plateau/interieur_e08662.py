"""E08662 — Maison-atelier de finition des portefeuilles pliants ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E08662', 'entrance_id': '108662', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1334.260000000', 'plan_z': '3156.770000000', 'game_x': '4168.259765625', 'game_y': '0.174919993', 'game_z': '2938.770019531', 'angle_rad': '2.931280481', 'sx': '1.050555568', 'sy': '1.079239845', 'sz': '0.890517229', 'threshold_x': '4167.307911453', 'threshold_z': '2934.311035156', 'outward_x': '-0.208765204', 'outward_z': '-0.977965792', 'shell_width': '17.481244654', 'shell_depth': '9.118896429', 'ground_storey_height': '3.875550284', 'upper_storey_height': '3.356435919', 'storeys': '3', 'door_width': '2.374255584', 'door_height': '2.959275656', 'door_local_x': '0.000000000', 'door_local_z': '4.559448215', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
