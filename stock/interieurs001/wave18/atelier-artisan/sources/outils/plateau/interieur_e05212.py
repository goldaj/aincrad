"""E05212 — Atelier des fabricants de casiers de tasses à poser ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05212', 'entrance_id': '105212', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '299.670000000', 'plan_z': '2567.760000000', 'game_x': '3133.669921875', 'game_y': '0.909999967', 'game_z': '2349.760009766', 'angle_rad': '0.254468990', 'sx': '1.206666695', 'sy': '1.094314933', 'sz': '1.017241364', 'threshold_x': '3132.358834534', 'threshold_z': '2354.800563965', 'outward_x': '-0.251731534', 'outward_z': '0.967797104', 'shell_width': '20.078933799', 'shell_depth': '10.416551570', 'ground_storey_height': '4.089454904', 'upper_storey_height': '3.403319441', 'storeys': '3', 'door_width': '2.727066730', 'door_height': '3.000611546', 'door_local_x': '0.000000000', 'door_local_z': '5.208275785', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
