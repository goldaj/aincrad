"""E07061 — Maison-atelier de pliage de rubans à bande centrale ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E07061', 'entrance_id': '107061', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1447.300000000', 'plan_z': '2872.740000000', 'game_x': '4281.299804688', 'game_y': '0.529999971', 'game_z': '2654.739990234', 'angle_rad': '2.778389647', 'sx': '0.868333319', 'sy': '0.935075462', 'sz': '0.876724140', 'threshold_x': '4279.705058441', 'threshold_z': '2650.543997192', 'outward_x': '-0.355270105', 'outward_z': '-0.934763688', 'shell_width': '14.449066434', 'shell_depth': '8.977655195', 'ground_storey_height': '3.580403943', 'upper_storey_height': '2.908084686', 'storeys': '2', 'door_width': '1.962433302', 'door_height': '2.563976916', 'door_local_x': '0.000000000', 'door_local_z': '4.488827597', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=198
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
