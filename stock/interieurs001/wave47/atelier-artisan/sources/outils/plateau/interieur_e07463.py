"""E07463 — Maison-atelier de montage des petits supports de notes sur double pied ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E07463', 'entrance_id': '107463', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1826.250000000', 'plan_z': '2941.950000000', 'game_x': '4660.250000000', 'game_y': '0.444199979', 'game_z': '2723.949951172', 'angle_rad': '0.245044233', 'sx': '1.342222201', 'sy': '0.950341463', 'sz': '0.827586235', 'threshold_x': '4659.222048492', 'threshold_z': '2728.060611877', 'outward_x': '-0.242599237', 'outward_z': '0.970126595', 'shell_width': '22.334577431', 'shell_depth': '8.474483049', 'ground_storey_height': '3.638857462', 'upper_storey_height': '2.955561950', 'storeys': '2', 'door_width': '3.033422175', 'door_height': '2.605836292', 'door_local_x': '0.000000000', 'door_local_z': '4.237241525', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
