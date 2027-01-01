"""E07431 — Maison-atelier de montage des petits supports de notes sur piétement carré ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E07431', 'entrance_id': '107431', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1049.560000000', 'plan_z': '2936.220000000', 'game_x': '1784.439941406', 'game_y': '0.449999988', 'game_z': '2718.219970703', 'angle_rad': '-0.401600285', 'sx': '1.307777727', 'sy': '1.035704613', 'sz': '0.885344803', 'threshold_x': '1786.211840363', 'threshold_z': '2722.392278137', 'outward_x': '0.390891803', 'outward_z': '0.920436635', 'shell_width': '21.761421380', 'shell_depth': '9.065930782', 'ground_storey_height': '3.965712962', 'upper_storey_height': '3.221041346', 'storeys': '2', 'door_width': '2.955577663', 'door_height': '2.839902048', 'door_local_x': '0.000000000', 'door_local_z': '4.532965391', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
