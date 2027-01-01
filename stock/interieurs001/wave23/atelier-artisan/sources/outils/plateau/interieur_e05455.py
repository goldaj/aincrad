"""E05455 — Maison-atelier de pose des plaques de coffret décoratives ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05455', 'entrance_id': '105455', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-698.790000000', 'plan_z': '2606.580000000', 'game_x': '2135.209960938', 'game_y': '0.859999955', 'game_z': '2388.580078125', 'angle_rad': '0.379609080', 'sx': '1.405555588', 'sy': '1.064851284', 'sz': '1.130172405', 'threshold_x': '2133.065736694', 'threshold_z': '2393.954618530', 'outward_x': '-0.370557408', 'outward_z': '0.928809565', 'shell_width': '23.388444988', 'shell_depth': '11.572965423', 'ground_storey_height': '3.823880961', 'upper_storey_height': '3.311687493', 'storeys': '3', 'door_width': '3.176555629', 'door_height': '2.919822221', 'door_local_x': '0.000000000', 'door_local_z': '5.786482712', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=67
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
