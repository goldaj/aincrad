"""E09317 — Maison-atelier de montage des petites trousses à double couture ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09317', 'entrance_id': '109317', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1474.900000000', 'plan_z': '3253.250000000', 'game_x': '4308.899902344', 'game_y': '0.059000000', 'game_z': '3035.250000000', 'angle_rad': '-0.295833290', 'sx': '1.047222259', 'sy': '0.961118400', 'sz': '1.041379318', 'threshold_x': '4310.454337769', 'threshold_z': '3040.350243530', 'outward_x': '0.291537042', 'outward_z': '0.956559540', 'shell_width': '17.425778391', 'shell_depth': '10.663724220', 'ground_storey_height': '3.451376175', 'upper_storey_height': '2.989078224', 'storeys': '3', 'door_width': '2.366722306', 'door_height': '2.635386653', 'door_local_x': '0.000000000', 'door_local_z': '5.331862110', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
