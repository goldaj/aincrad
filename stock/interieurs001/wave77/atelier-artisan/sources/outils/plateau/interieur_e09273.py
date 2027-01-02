"""E09273 — Maison-atelier de pains ronds à deux incisions et trois grains ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E09273', 'entrance_id': '109273', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1767.690000000', 'plan_z': '3247.190000000', 'game_x': '1066.310058594', 'game_y': '0.059999999', 'game_z': '3029.189941406', 'angle_rad': '-2.479065652', 'sx': '0.762222204', 'sy': '1.116911411', 'sz': '0.916379317', 'threshold_x': '1069.196075439', 'threshold_z': '3025.490687866', 'outward_x': '0.615111204', 'outward_z': '-0.788440364', 'shell_width': '12.683377472', 'shell_depth': '9.383724205', 'ground_storey_height': '4.010828878', 'upper_storey_height': '3.473594489', 'storeys': '3', 'door_width': '1.722622181', 'door_height': '3.062571090', 'door_local_x': '0.000000000', 'door_local_z': '4.691862102', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
