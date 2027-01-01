"""E08684 — Maison-atelier de gâteaux à deux fruits et crème centrale ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E08684', 'entrance_id': '108684', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1723.140000000', 'plan_z': '3160.190000000', 'game_x': '1110.859985352', 'game_y': '0.170000002', 'game_z': '2942.189941406', 'angle_rad': '0.635997965', 'sx': '0.876666677', 'sy': '1.009729028', 'sz': '1.057758613', 'threshold_x': '1107.643150024', 'threshold_z': '2946.546779480', 'outward_x': '-0.593980652', 'outward_z': '0.804479325', 'shell_width': '14.587733513', 'shell_depth': '10.831448199', 'ground_storey_height': '3.773357377', 'upper_storey_height': '3.140257276', 'storeys': '3', 'door_width': '1.981266691', 'door_height': '2.768676994', 'door_local_x': '0.000000000', 'door_local_z': '5.415724100', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
