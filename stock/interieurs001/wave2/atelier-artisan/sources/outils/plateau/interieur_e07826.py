"""E07826 — Petite vaisselle des campements ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07826', 'entrance_id': '107826', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+10', 'plan_x': '-470.980000000', 'plan_z': '3009.920000000', 'game_x': '2363.020019531', 'game_y': '0.359999985', 'game_z': '2791.919921875', 'angle_rad': '0.370358853', 'sx': '0.770000005', 'sy': '1.099372625', 'sz': '0.949999995', 'threshold_x': '2361.259494781', 'threshold_z': '2796.454130554', 'outward_x': '-0.361949977', 'outward_z': '0.932197519', 'shell_width': '12.812800077', 'shell_depth': '9.727999947', 'ground_storey_height': '4.114951737', 'upper_storey_height': '3.419048865', 'storeys': '3', 'door_width': '1.660890010', 'door_height': '2.934225537', 'door_local_x': '0.000000000', 'door_local_z': '4.863999973', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=264
ROLE_INDEX=35
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
