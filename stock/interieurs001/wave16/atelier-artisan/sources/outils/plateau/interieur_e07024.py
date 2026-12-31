"""E07024 — Atelier des linges de bain roulés ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E07024', 'entrance_id': '107024', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+10', 'plan_x': '-1944.890000000', 'plan_z': '2866.600000000', 'game_x': '889.109985352', 'game_y': '0.535599947', 'game_z': '2648.600097656', 'angle_rad': '2.930931411', 'sx': '0.988888873', 'sy': '1.036489367', 'sz': '0.939655162', 'threshold_x': '888.103966446', 'threshold_z': '2643.895421448', 'outward_x': '-0.209106570', 'outward_z': '-0.977892858', 'shell_width': '16.455110840', 'shell_depth': '9.622068856', 'ground_storey_height': '4.178088640', 'upper_storey_height': '3.223481933', 'storeys': '2', 'door_width': '2.234888852', 'door_height': '2.842053846', 'door_local_x': '0.000000000', 'door_local_z': '4.811034428', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
