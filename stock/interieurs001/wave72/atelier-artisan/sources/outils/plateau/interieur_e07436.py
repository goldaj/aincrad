"""E07436 — Maison-atelier de cahiers à couverture barrée et insigne en V ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07436', 'entrance_id': '107436', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+10', 'plan_x': '716.080000000', 'plan_z': '2936.900000000', 'game_x': '3550.080078125', 'game_y': '0.449999988', 'game_z': '2718.899902344', 'angle_rad': '3.022561196', 'sx': '0.827777773', 'sy': '0.972784221', 'sz': '1.179310334', 'threshold_x': '3549.363053970', 'threshold_z': '2712.904558105', 'outward_x': '-0.118750574', 'outward_z': '-0.992924116', 'shell_width': '13.774222146', 'shell_depth': '12.076137822', 'ground_storey_height': '3.493268138', 'upper_storey_height': '3.025358928', 'storeys': '3', 'door_width': '1.870777767', 'door_height': '2.667374334', 'door_local_x': '0.000000000', 'door_local_z': '6.038068911', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=196
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
