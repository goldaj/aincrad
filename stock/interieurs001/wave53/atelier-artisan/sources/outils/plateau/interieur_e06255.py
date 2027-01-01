"""E06255 — Maison-atelier de tasses à anse trapézoïdale ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E06255', 'entrance_id': '106255', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-1951.720000000', 'plan_z': '2736.670000000', 'game_x': '882.280029297', 'game_y': '0.695320010', 'game_z': '2518.669921875', 'angle_rad': '2.907194933', 'sx': '1.167777814', 'sy': '0.983936369', 'sz': '1.201724087', 'threshold_x': '880.850990753', 'threshold_z': '2512.685347290', 'outward_x': '-0.232257218', 'outward_z': '-0.972654401', 'shell_width': '19.431822825', 'shell_depth': '12.305654655', 'ground_storey_height': '3.533315503', 'upper_storey_height': '3.060042109', 'storeys': '3', 'door_width': '2.639177860', 'door_height': '2.697953525', 'door_local_x': '0.000000000', 'door_local_z': '6.152827328', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
