"""E07303 — Maison-atelier de treillis à nervures courtes et croisillon ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E07303', 'entrance_id': '107303', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1955.230000000', 'plan_z': '2915.940000000', 'game_x': '4789.229980469', 'game_y': '0.469999999', 'game_z': '2697.939941406', 'angle_rad': '-2.827433389', 'sx': '1.326111125', 'sy': '1.112573743', 'sz': '0.827586193', 'threshold_x': '4790.539360046', 'threshold_z': '2693.910085449', 'outward_x': '0.309016994', 'outward_z': '-0.951056516', 'shell_width': '22.066489119', 'shell_depth': '8.474482618', 'ground_storey_height': '3.995252311', 'upper_storey_height': '3.460104340', 'storeys': '3', 'door_width': '2.997011142', 'door_height': '3.050677203', 'door_local_x': '0.000000000', 'door_local_z': '4.237241309', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=215
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
