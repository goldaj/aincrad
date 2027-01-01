"""E05230 — Maison-atelier des petites vasques à une anse ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05230', 'entrance_id': '105230', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-2020.990000000', 'plan_z': '2570.570000000', 'game_x': '813.010009766', 'game_y': '0.909719944', 'game_z': '2352.570068359', 'angle_rad': '2.960602010', 'sx': '0.707777766', 'sy': '1.114686728', 'sz': '1.089655202', 'threshold_x': '812.005760574', 'threshold_z': '2347.082162476', 'outward_x': '-0.180004124', 'outward_z': '-0.983665856', 'shell_width': '11.777422025', 'shell_depth': '11.158069264', 'ground_storey_height': '4.002840039', 'upper_storey_height': '3.466675723', 'storeys': '3', 'door_width': '1.599577751', 'door_height': '3.056471007', 'door_local_x': '0.000000000', 'door_local_z': '5.579034632', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
