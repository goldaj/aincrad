"""E08598 — Maison-atelier de treillis à nervures courbes en V inversé ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E08598', 'entrance_id': '108598', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-789.380000000', 'plan_z': '3145.950000000', 'game_x': '2044.619995117', 'game_y': '0.189999998', 'game_z': '2927.949951172', 'angle_rad': '-2.753955025', 'sx': '0.827222195', 'sy': '1.040532351', 'sz': '0.897413811', 'threshold_x': '2046.356824799', 'threshold_z': '2923.696102295', 'outward_x': '0.378002378', 'outward_z': '-0.925804624', 'shell_width': '13.764977322', 'shell_depth': '9.189517422', 'ground_storey_height': '3.736551671', 'upper_storey_height': '3.236055610', 'storeys': '3', 'door_width': '1.869522160', 'door_height': '2.853139705', 'door_local_x': '0.000000000', 'door_local_z': '4.594758711', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
