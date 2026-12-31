"""E07105 — Sacs roulés de couchage ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07105', 'entrance_id': '107105', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1557.300000000', 'plan_z': '2881.280000000', 'game_x': '1276.699951172', 'game_y': '0.519999981', 'game_z': '2663.280029297', 'angle_rad': '0.320093381', 'sx': '1.442777762', 'sy': '1.120818973', 'sz': '0.920689671', 'threshold_x': '1275.216688232', 'threshold_z': '2667.754521179', 'outward_x': '-0.314655200', 'outward_z': '0.949206039', 'shell_width': '24.007821962', 'shell_depth': '9.427862229', 'ground_storey_height': '4.024860931', 'upper_storey_height': '3.485747005', 'storeys': '3', 'door_width': '3.260677742', 'door_height': '3.073285623', 'door_local_x': '0.000000000', 'door_local_z': '4.713931115', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
