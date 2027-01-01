"""E08465 — Maison-atelier de montage des étuis à bride plate sous fermoir ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08465', 'entrance_id': '108465', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1424.220000000', 'plan_z': '3125.970000000', 'game_x': '1409.780029297', 'game_y': '0.209999993', 'game_z': '2907.969970703', 'angle_rad': '0.192858896', 'sx': '0.859999977', 'sy': '1.089734674', 'sz': '1.126724091', 'threshold_x': '1408.674343796', 'threshold_z': '2913.631845703', 'outward_x': '-0.191665567', 'outward_z': '0.981460295', 'shell_width': '14.310399625', 'shell_depth': '11.537654691', 'ground_storey_height': '4.172594065', 'upper_storey_height': '3.389074835', 'storeys': '2', 'door_width': '1.943599949', 'door_height': '2.988052475', 'door_local_x': '0.000000000', 'door_local_z': '5.768827346', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=257
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
