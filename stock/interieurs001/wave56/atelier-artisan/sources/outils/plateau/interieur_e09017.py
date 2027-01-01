"""E09017 — Maison-atelier de figurines de renards à queue haute ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09017', 'entrance_id': '109017', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-1027.070000000', 'plan_z': '3210.670000000', 'game_x': '1806.930053711', 'game_y': '0.109999999', 'game_z': '2992.669921875', 'angle_rad': '-2.664943223', 'sx': '1.426666620', 'sy': '1.028403878', 'sz': '0.958620686', 'threshold_x': '1809.181930237', 'threshold_z': '2988.308858948', 'outward_x': '0.458804651', 'outward_z': '-0.888537164', 'shell_width': '23.739732559', 'shell_depth': '9.816275820', 'ground_storey_height': '3.937758450', 'upper_storey_height': '3.198336061', 'storeys': '2', 'door_width': '3.224266561', 'door_height': '2.819883434', 'door_local_x': '0.000000000', 'door_local_z': '4.908137910', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=346
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
