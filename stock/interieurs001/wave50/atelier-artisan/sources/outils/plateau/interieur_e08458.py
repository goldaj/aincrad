"""E08458 — Maison-atelier de présentation des petits plats à deux tranches et ramequin ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E08458', 'entrance_id': '108458', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+11', 'plan_x': '1583.920000000', 'plan_z': '3124.550000000', 'game_x': '4417.919921875', 'game_y': '0.213799998', 'game_z': '2906.550048828', 'angle_rad': '2.832843917', 'sx': '1.140555612', 'sy': '0.976851642', 'sz': '0.900000019', 'threshold_x': '4416.519703674', 'threshold_z': '2902.159940186', 'outward_x': '-0.303866778', 'outward_z': '-0.952714533', 'shell_width': '18.978845382', 'shell_depth': '9.216000196', 'ground_storey_height': '3.740364938', 'upper_storey_height': '3.038008607', 'storeys': '2', 'door_width': '2.577655683', 'door_height': '2.678527203', 'door_local_x': '0.000000000', 'door_local_z': '4.608000098', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
