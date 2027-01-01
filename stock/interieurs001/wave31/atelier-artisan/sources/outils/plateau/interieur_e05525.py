"""E05525 — Maison-atelier de tournage de porte-bougies à trois moulures ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E05525', 'entrance_id': '105525', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-466.590000000', 'plan_z': '2617.680000000', 'game_x': '2367.409912109', 'game_y': '0.841279984', 'game_z': '2399.679931641', 'angle_rad': '-2.488315932', 'sx': '1.101666673', 'sy': '0.999714077', 'sz': '1.062068939', 'threshold_x': '2370.714957581', 'threshold_z': '2395.361799316', 'outward_x': '0.607791697', 'outward_z': '-0.794096501', 'shell_width': '18.331733436', 'shell_depth': '10.875585931', 'ground_storey_height': '3.827905199', 'upper_storey_height': '3.109110778', 'storeys': '2', 'door_width': '2.489766681', 'door_height': '2.741215998', 'door_local_x': '0.000000000', 'door_local_z': '5.437792966', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
