"""E05703 — Maison-atelier de montage de bancs miniatures à deux arcs ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E05703', 'entrance_id': '105703', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+09', 'plan_x': '2292.310000000', 'plan_z': '2647.030000000', 'game_x': '5126.310058594', 'game_y': '0.810000002', 'game_z': '2429.030029297', 'angle_rad': '-2.877349799', 'sx': '1.367222202', 'sy': '1.113285780', 'sz': '0.840517222', 'threshold_x': '5127.434026642', 'threshold_z': '2424.875951538', 'outward_x': '0.261178477', 'outward_z': '-0.965290528', 'shell_width': '22.750577437', 'shell_depth': '8.606896351', 'ground_storey_height': '4.160348960', 'upper_storey_height': '3.462318776', 'storeys': '3', 'door_width': '3.089922176', 'door_height': '3.052629609', 'door_local_x': '0.000000000', 'door_local_z': '4.303448175', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
