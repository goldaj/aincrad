"""E05741 — Pages du levant ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E05741', 'entrance_id': '105741', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '829.970000000', 'plan_z': '2652.750000000', 'game_x': '3663.969970703', 'game_y': '0.800999939', 'game_z': '2434.750000000', 'angle_rad': '-0.556236418', 'sx': '0.881666685', 'sy': '1.047282457', 'sz': '0.980172431', 'threshold_x': '3666.619698181', 'threshold_z': '2439.011937866', 'outward_x': '0.527993730', 'outward_z': '0.849248268', 'shell_width': '14.670933632', 'shell_depth': '10.036965694', 'ground_storey_height': '4.142002119', 'upper_storey_height': '3.257048442', 'storeys': '2', 'door_width': '1.638136700', 'door_height': '2.795196879', 'door_local_x': '0.000000000', 'door_local_z': '5.018482847', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=51
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
