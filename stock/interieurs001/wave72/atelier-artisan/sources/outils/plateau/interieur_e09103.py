"""E09103 — Maison-atelier de plateaux avec coupe et deux petites tranches carrées ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09103', 'entrance_id': '109103', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-1004.720000000', 'plan_z': '3222.670000000', 'game_x': '1829.280029297', 'game_y': '0.099999994', 'game_z': '3004.669921875', 'angle_rad': '-2.680825725', 'sx': '0.962777789', 'sy': '1.073721290', 'sz': '0.990517238', 'threshold_x': '1831.534973602', 'threshold_z': '3000.127366028', 'outward_x': '0.444635185', 'outward_z': '-0.895711757', 'shell_width': '16.020622404', 'shell_depth': '10.142896518', 'ground_storey_height': '3.855733151', 'upper_storey_height': '3.339273211', 'storeys': '3', 'door_width': '2.175877802', 'door_height': '2.944143776', 'door_local_x': '0.000000000', 'door_local_z': '5.071448259', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
