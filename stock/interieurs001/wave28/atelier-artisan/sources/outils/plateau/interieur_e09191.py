"""E09191 — Maison-atelier de montage de petits mobiles à cadre en forme de toit ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E09191', 'entrance_id': '109191', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+11', 'plan_x': '-1241.250000000', 'plan_z': '3235.080000000', 'game_x': '1592.750000000', 'game_y': '0.079999998', 'game_z': '3017.080078125', 'angle_rad': '-2.636668892', 'sx': '1.370000023', 'sy': '1.030144334', 'sz': '1.107758635', 'threshold_x': '1595.493643799', 'threshold_z': '3012.116120605', 'outward_x': '0.483740717', 'outward_z': '-0.875211357', 'shell_width': '22.796800376', 'shell_depth': '11.343448426', 'ground_storey_height': '3.849649376', 'upper_storey_height': '3.203748878', 'storeys': '3', 'door_width': '3.096200051', 'door_height': '2.824655763', 'door_local_x': '0.000000000', 'door_local_z': '5.671724213', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=359
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
