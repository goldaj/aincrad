"""E08834 — Maison-atelier de finition des pochettes à boucle de fil ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08834', 'entrance_id': '108834', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+11', 'plan_x': '1039.920000000', 'plan_z': '3182.720000000', 'game_x': '3873.919921875', 'game_y': '0.149999991', 'game_z': '2964.719970703', 'angle_rad': '-0.521678912', 'sx': '1.098888885', 'sy': '0.921453595', 'sz': '0.928448295', 'threshold_x': '3876.288841400', 'threshold_z': '2968.841312561', 'outward_x': '0.498336429', 'outward_z': '0.866983739', 'shell_width': '18.285511047', 'shell_depth': '9.507310540', 'ground_storey_height': '3.714379442', 'upper_storey_height': '2.865720681', 'storeys': '2', 'door_width': '2.483488880', 'door_height': '2.526625758', 'door_local_x': '0.000000000', 'door_local_z': '4.753655270', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
