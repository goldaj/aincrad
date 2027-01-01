"""E09885 — Maison-atelier de montage des petits supports de linge et boîte ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09885', 'entrance_id': '109885', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+12', 'plan_x': '725.820000000', 'plan_z': '3337.120000000', 'game_x': '3559.820068359', 'game_y': '-0.049999997', 'game_z': '3119.120117188', 'angle_rad': '-2.870368492', 'sx': '0.905000029', 'sy': '1.029833078', 'sz': '1.047413782', 'threshold_x': '3561.256810608', 'threshold_z': '3113.953401489', 'outward_x': '0.267911048', 'outward_z': '-0.963443652', 'shell_width': '15.059200475', 'shell_depth': '10.725517124', 'ground_storey_height': '4.151257139', 'upper_storey_height': '3.202780874', 'storeys': '2', 'door_width': '2.045300064', 'door_height': '2.823802301', 'door_local_x': '0.000000000', 'door_local_z': '5.362758562', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=396
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
