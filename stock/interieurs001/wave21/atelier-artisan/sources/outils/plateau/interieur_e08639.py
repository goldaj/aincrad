"""E08639 — Maison-atelier de préparation des douceurs aux baies ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E08639', 'entrance_id': '108639', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1641.580000000', 'plan_z': '3152.280000000', 'game_x': '1192.420043945', 'game_y': '0.182879999', 'game_z': '2934.280029297', 'angle_rad': '0.154112572', 'sx': '1.005000018', 'sy': '1.150412321', 'sz': '0.942241392', 'threshold_x': '1191.679501953', 'threshold_z': '2939.047128601', 'outward_x': '-0.153503249', 'outward_z': '0.988148143', 'shell_width': '16.723200292', 'shell_depth': '9.648551854', 'ground_storey_height': '4.131130645', 'upper_storey_height': '3.577782319', 'storeys': '3', 'door_width': '2.271300040', 'door_height': '3.154430584', 'door_local_x': '0.000000000', 'door_local_z': '4.824275927', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=215
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
