"""E06020 — Maison-atelier de plaques décoratives à bord torsadé ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06020', 'entrance_id': '106020', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-1836.690000000', 'plan_z': '2698.100000000', 'game_x': '997.309997559', 'game_y': '0.740000010', 'game_z': '2480.100097656', 'angle_rad': '-2.563714122', 'sx': '1.076666654', 'sy': '1.037254691', 'sz': '1.022413772', 'threshold_x': '1000.169474792', 'threshold_z': '2475.715341492', 'outward_x': '0.546248176', 'outward_z': '-0.837623382', 'shell_width': '17.915733115', 'shell_depth': '10.469517023', 'ground_storey_height': '3.876220781', 'upper_storey_height': '3.225862089', 'storeys': '3', 'door_width': '2.433266637', 'door_height': '2.844152363', 'door_local_x': '0.000000000', 'door_local_z': '5.234758511', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=50
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
