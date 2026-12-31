"""E06424 — Serviettes à franges ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E06424', 'entrance_id': '106424', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1199.440000000', 'plan_z': '2765.370000000', 'game_x': '1634.560058594', 'game_y': '0.660519958', 'game_z': '2547.370117188', 'angle_rad': '-2.651155152', 'sx': '0.786111109', 'sy': '1.087055326', 'sz': '0.855172417', 'threshold_x': '1636.622375946', 'threshold_z': '2543.507739868', 'outward_x': '0.471011865', 'outward_z': '-0.882126875', 'shell_width': '13.080888851', 'shell_depth': '8.756965552', 'ground_storey_height': '4.154725454', 'upper_storey_height': '3.380742062', 'storeys': '2', 'door_width': '1.460594440', 'door_height': '2.901350664', 'door_local_x': '0.000000000', 'door_local_z': '4.378482776', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
