"""E07424 — Maison-atelier de montage des petits carnets à élastique ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E07424', 'entrance_id': '107424', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2105.320000000', 'plan_z': '2935.770000000', 'game_x': '728.679992676', 'game_y': '0.449999988', 'game_z': '2717.770019531', 'angle_rad': '-0.006283186', 'sx': '1.357222168', 'sy': '1.082275748', 'sz': '0.861206901', 'threshold_x': '728.707697442', 'threshold_z': '2722.179311829', 'outward_x': '0.006283144', 'outward_z': '0.999980261', 'shell_width': '22.584176871', 'shell_depth': '8.818758669', 'ground_storey_height': '3.886452212', 'upper_storey_height': '3.365877577', 'storeys': '3', 'door_width': '3.067322099', 'door_height': '2.967600102', 'door_local_x': '0.000000000', 'door_local_z': '4.409379335', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=184
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
