"""E08666 — Maison-atelier de pots à fleurs à deux corolles hautes ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08666', 'entrance_id': '108666', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2201.840000000', 'plan_z': '3157.140000000', 'game_x': '632.159973145', 'game_y': '0.173439994', 'game_z': '2939.139892578', 'angle_rad': '0.297404110', 'sx': '0.765555534', 'sy': '1.086880088', 'sz': '1.206034539', 'threshold_x': '630.350485992', 'threshold_z': '2945.043713989', 'outward_x': '-0.293039265', 'outward_z': '0.956100407', 'shell_width': '12.738844094', 'shell_depth': '12.349793684', 'ground_storey_height': '4.161663856', 'upper_storey_height': '3.380197073', 'storeys': '2', 'door_width': '1.730155508', 'door_height': '2.980225201', 'door_local_x': '0.000000000', 'door_local_z': '6.174896842', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
