"""E05403 — Maison-atelier de coffrets à motif géométrique en façade ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E05403', 'entrance_id': '105403', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1638.410000000', 'plan_z': '2598.140000000', 'game_x': '1195.589965820', 'game_y': '0.870000005', 'game_z': '2380.139892578', 'angle_rad': '0.604058445', 'sx': '1.420555553', 'sy': '1.077535391', 'sz': '0.970689641', 'threshold_x': '1192.767107544', 'threshold_z': '2384.230330811', 'outward_x': '-0.567987393', 'outward_z': '0.823037254', 'shell_width': '23.638044402', 'shell_depth': '9.939861927', 'ground_storey_height': '4.026749756', 'upper_storey_height': '3.351135066', 'storeys': '3', 'door_width': '3.210455550', 'door_height': '2.954602042', 'door_local_x': '0.000000000', 'door_local_z': '4.969930963', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
