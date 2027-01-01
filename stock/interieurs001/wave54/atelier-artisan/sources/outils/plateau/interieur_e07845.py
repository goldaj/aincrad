"""E07845 — Maison-atelier de plateaux avec coupe et fromage en deux morceaux ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07845', 'entrance_id': '107845', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2390.710000000', 'plan_z': '3014.300000000', 'game_x': '443.290008545', 'game_y': '0.354799986', 'game_z': '2796.300048828', 'angle_rad': '0.255690736', 'sx': '1.219999983', 'sy': '1.079340935', 'sz': '0.843965494', 'threshold_x': '442.197142105', 'threshold_z': '2800.480668030', 'outward_x': '-0.252913748', 'outward_z': '0.967488830', 'shell_width': '20.300799720', 'shell_depth': '8.642206654', 'ground_storey_height': '4.132796439', 'upper_storey_height': '3.356750307', 'storeys': '2', 'door_width': '2.757199962', 'door_height': '2.959552843', 'door_local_x': '0.000000000', 'door_local_z': '4.321103327', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=305
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
