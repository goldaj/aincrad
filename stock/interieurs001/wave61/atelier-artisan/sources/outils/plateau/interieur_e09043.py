"""E09043 — Maison-atelier de figurines de petits poissons à nageoires latérales ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09043', 'entrance_id': '109043', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-978.580000000', 'plan_z': '3214.160000000', 'game_x': '1855.420043945', 'game_y': '0.105359994', 'game_z': '2996.159912109', 'angle_rad': '-2.611012552', 'sx': '0.752222196', 'sy': '1.017452717', 'sz': '0.914655165', 'threshold_x': '1857.789817505', 'threshold_z': '2992.120730896', 'outward_x': '0.506033772', 'outward_z': '-0.862513665', 'shell_width': '12.516977338', 'shell_depth': '9.366068887', 'ground_storey_height': '3.653672706', 'upper_storey_height': '3.164277949', 'storeys': '3', 'door_width': '1.700022162', 'door_height': '2.789855350', 'door_local_x': '0.000000000', 'door_local_z': '4.683034443', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
