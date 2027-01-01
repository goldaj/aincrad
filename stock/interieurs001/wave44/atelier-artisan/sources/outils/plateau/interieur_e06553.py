"""E06553 — Maison-atelier de couture des pochettes à boucle de cordon ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06553', 'entrance_id': '106553', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1144.820000000', 'plan_z': '2786.410000000', 'game_x': '3978.820068359', 'game_y': '0.629999995', 'game_z': '2568.409912109', 'angle_rad': '-0.151320045', 'sx': '1.025000031', 'sy': '0.943823755', 'sz': '1.214655190', 'threshold_x': '3979.757545700', 'threshold_z': '2574.557881470', 'outward_x': '0.150743224', 'outward_z': '0.988572951', 'shell_width': '17.056000515', 'shell_depth': '12.438069146', 'ground_storey_height': '3.613901157', 'upper_storey_height': '2.935291877', 'storeys': '2', 'door_width': '2.316500070', 'door_height': '2.587964736', 'door_local_x': '0.000000000', 'door_local_z': '6.219034573', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=153
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
