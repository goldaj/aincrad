"""E07647 — Maison-atelier de montage des petits albums à signet externe ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E07647', 'entrance_id': '107647', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2159.590000000', 'plan_z': '2974.750000000', 'game_x': '674.409973145', 'game_y': '0.402999997', 'game_z': '2756.750000000', 'angle_rad': '0.027925270', 'sx': '1.193888870', 'sy': '0.941070974', 'sz': '0.935344831', 'threshold_x': '674.276257381', 'threshold_z': '2761.537098389', 'outward_x': '-0.027921640', 'outward_z': '0.999610115', 'shell_width': '19.866310793', 'shell_depth': '9.577931068', 'ground_storey_height': '3.793457096', 'upper_storey_height': '2.926730729', 'storeys': '2', 'door_width': '2.698188846', 'door_height': '2.580416610', 'door_local_x': '0.000000000', 'door_local_z': '4.788965534', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
