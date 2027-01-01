"""E09575 — Maison-atelier de montage des petites maquettes d’échelle à trois marches ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E09575', 'entrance_id': '109575', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-2050.060000000', 'plan_z': '3288.780000000', 'game_x': '783.940002441', 'game_y': '0.010000000', 'game_z': '3070.780029297', 'angle_rad': '2.668259382', 'sx': '0.995555574', 'sy': '0.989849687', 'sz': '0.880172446', 'threshold_x': '781.885696869', 'threshold_z': '3066.769017334', 'outward_x': '-0.455855603', 'outward_z': '-0.890053745', 'shell_width': '16.566044759', 'shell_depth': '9.012965850', 'ground_storey_height': '3.790134450', 'upper_storey_height': '3.078432525', 'storeys': '2', 'door_width': '2.249955598', 'door_height': '2.714167841', 'door_local_x': '0.000000000', 'door_local_z': '4.506482925', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=344
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
