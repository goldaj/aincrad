"""E07988 — Maison-atelier de pains ovales à motif de feuille ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E07988', 'entrance_id': '107988', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1095.250000000', 'plan_z': '3042.210000000', 'game_x': '1738.750000000', 'game_y': '0.319999993', 'game_z': '2824.209960938', 'angle_rad': '-0.032637657', 'sx': '1.216666626', 'sy': '1.001991630', 'sz': '0.914655170', 'threshold_x': '1738.902816143', 'threshold_z': '2828.890501404', 'outward_x': '0.032631863', 'outward_z': '0.999467439', 'shell_width': '20.245332657', 'shell_depth': '9.366068936', 'ground_storey_height': '3.744442720', 'upper_storey_height': '3.116193968', 'storeys': '3', 'door_width': '2.749666575', 'door_height': '2.747461048', 'door_local_x': '0.000000000', 'door_local_z': '4.683034468', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=232
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
