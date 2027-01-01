"""E08401 — Maison-atelier de plateaux avec coupe de fruits et deux tranches ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E08401', 'entrance_id': '108401', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2512.340000000', 'plan_z': '3113.660000000', 'game_x': '321.660003662', 'game_y': '0.229999989', 'game_z': '2895.659912109', 'angle_rad': '2.519033740', 'sx': '1.413888905', 'sy': '1.072891593', 'sz': '0.870689640', 'threshold_x': '319.060513000', 'threshold_z': '2892.038338318', 'outward_x': '-0.583115901', 'outward_z': '-0.812388975', 'shell_width': '23.527111381', 'shell_depth': '8.915861916', 'ground_storey_height': '3.852753710', 'upper_storey_height': '3.336692854', 'storeys': '3', 'door_width': '3.195388926', 'door_height': '2.941868748', 'door_local_x': '0.000000000', 'door_local_z': '4.457930958', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
