"""E05713 — Maison-atelier de plaques à deux arcs gravés ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E05713', 'entrance_id': '105713', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1133.570000000', 'plan_z': '2647.910000000', 'game_x': '3967.570068359', 'game_y': '0.810000002', 'game_z': '2429.909912109', 'angle_rad': '3.023084793', 'sx': '0.845555534', 'sy': '1.055240750', 'sz': '1.116379345', 'threshold_x': '3966.894278183', 'threshold_z': '2424.234140015', 'outward_x': '-0.118230666', 'outward_z': '-0.992986158', 'shell_width': '14.070044093', 'shell_depth': '11.431724495', 'ground_storey_height': '4.040516833', 'upper_storey_height': '3.281798733', 'storeys': '2', 'door_width': '1.910955508', 'door_height': '2.893470137', 'door_local_x': '0.000000000', 'door_local_z': '5.715862248', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=131
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
