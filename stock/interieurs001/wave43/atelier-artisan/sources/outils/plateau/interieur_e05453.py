"""E05453 — Maison-atelier de montage de petits porte-bols à deux pieds évasés ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E05453', 'entrance_id': '105453', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2098.270000000', 'plan_z': '2606.210000000', 'game_x': '735.729980469', 'game_y': '0.859999955', 'game_z': '2388.209960938', 'angle_rad': '-0.180117989', 'sx': '1.411111056', 'sy': '1.016863942', 'sz': '0.966379301', 'threshold_x': '736.616368408', 'threshold_z': '2393.077779236', 'outward_x': '0.179145655', 'outward_z': '0.983822562', 'shell_width': '23.480887975', 'shell_depth': '9.895724039', 'ground_storey_height': '3.800020552', 'upper_storey_height': '3.162446860', 'storeys': '3', 'door_width': '3.189110987', 'door_height': '2.788240929', 'door_local_x': '0.000000000', 'door_local_z': '4.947862020', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=43
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
