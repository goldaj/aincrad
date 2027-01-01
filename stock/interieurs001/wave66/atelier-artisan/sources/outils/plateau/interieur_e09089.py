"""E09089 — Maison-atelier de plateaux avec pain long et deux noix ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09089', 'entrance_id': '109089', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1607.690000000', 'plan_z': '3221.410000000', 'game_x': '1226.310058594', 'game_y': '0.099999994', 'game_z': '3003.409912109', 'angle_rad': '0.137182868', 'sx': '1.077222267', 'sy': '1.080321789', 'sz': '1.019827615', 'threshold_x': '1225.596000443', 'threshold_z': '3008.582374268', 'outward_x': '-0.136752995', 'outward_z': '0.990605178', 'shell_width': '17.924978524', 'shell_depth': '10.443034774', 'ground_storey_height': '4.037162525', 'upper_storey_height': '3.359800763', 'storeys': '3', 'door_width': '2.434522324', 'door_height': '2.962242345', 'door_local_x': '0.000000000', 'door_local_z': '5.221517387', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=288
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
