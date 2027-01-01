"""E05475 — Maison-atelier de supports pour lampes à crochet et plateau ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05475', 'entrance_id': '105475', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+09', 'plan_x': '752.910000000', 'plan_z': '2610.210000000', 'game_x': '3586.909912109', 'game_y': '0.859999955', 'game_z': '2392.209960938', 'angle_rad': '2.666863079', 'sx': '0.932777768', 'sy': '1.061870337', 'sz': '0.881034454', 'threshold_x': '3584.847990723', 'threshold_z': '2388.197895813', 'outward_x': '-0.457097943', 'outward_z': '-0.889416365', 'shell_width': '15.521422064', 'shell_depth': '9.021792808', 'ground_storey_height': '3.968209448', 'upper_storey_height': '3.302416747', 'storeys': '3', 'door_width': '2.108077756', 'door_height': '2.911648463', 'door_local_x': '0.000000000', 'door_local_z': '4.510896404', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=76
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
