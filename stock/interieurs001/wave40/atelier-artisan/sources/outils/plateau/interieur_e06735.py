"""E06735 — Maison-atelier de couture des sacoches à rabat en pointe ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06735', 'entrance_id': '106735', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1930.370000000', 'plan_z': '2815.470000000', 'game_x': '903.630004883', 'game_y': '0.600119948', 'game_z': '2597.469970703', 'angle_rad': '-0.178023589', 'sx': '1.349444401', 'sy': '0.974976361', 'sz': '0.925862060', 'threshold_x': '904.469459839', 'threshold_z': '2602.135465088', 'outward_x': '0.177084745', 'outward_z': '0.984195607', 'shell_width': '22.454754831', 'shell_depth': '9.480827491', 'ground_storey_height': '3.501140112', 'upper_storey_height': '3.032176482', 'storeys': '3', 'door_width': '3.049744346', 'door_height': '2.673385181', 'door_local_x': '0.000000000', 'door_local_z': '4.740413745', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
