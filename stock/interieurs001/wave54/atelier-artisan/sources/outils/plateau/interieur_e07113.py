"""E07113 — Maison-atelier de jardinières à deux plantes et traverse basse ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07113', 'entrance_id': '107113', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1842.150000000', 'plan_z': '2882.230000000', 'game_x': '4676.149902344', 'game_y': '0.519999981', 'game_z': '2664.229980469', 'angle_rad': '0.305607147', 'sx': '0.733333333', 'sy': '1.005412459', 'sz': '0.994827601', 'threshold_x': '4674.617404327', 'threshold_z': '2669.087486877', 'outward_x': '-0.300872245', 'outward_z': '0.953664455', 'shell_width': '12.202666663', 'shell_depth': '10.187034638', 'ground_storey_height': '3.849724307', 'upper_storey_height': '3.126832749', 'storeys': '2', 'door_width': '1.657333333', 'door_height': '2.756840964', 'door_local_x': '0.000000000', 'door_local_z': '5.093517319', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=197
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
