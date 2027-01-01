"""E06605 — Maison-atelier de tressage des rubans à double fronce ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06605', 'entrance_id': '106605', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1425.330000000', 'plan_z': '2795.080000000', 'game_x': '1408.670043945', 'game_y': '0.621680021', 'game_z': '2577.080078125', 'angle_rad': '-2.825164456', 'sx': '1.228888883', 'sy': '0.999316096', 'sz': '0.879310333', 'threshold_x': '1410.070971069', 'threshold_z': '2572.801523743', 'outward_x': '0.311174079', 'outward_z': '-0.950352930', 'shell_width': '20.448711011', 'shell_depth': '9.004137806', 'ground_storey_height': '3.734444252', 'upper_storey_height': '3.107873060', 'storeys': '3', 'door_width': '2.777288875', 'door_height': '2.740124736', 'door_local_x': '0.000000000', 'door_local_z': '4.502068903', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=130
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
