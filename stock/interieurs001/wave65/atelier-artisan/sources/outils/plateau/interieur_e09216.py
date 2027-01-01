"""E09216 — Maison-atelier de broches à deux feuilles et perle centrale ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E09216', 'entrance_id': '109216', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+11', 'plan_x': '-1059.600000000', 'plan_z': '3238.110000000', 'game_x': '1774.400024414', 'game_y': '0.070000000', 'game_z': '3020.110107422', 'angle_rad': '-2.629338508', 'sx': '0.773333323', 'sy': '1.023266196', 'sz': '1.201724138', 'threshold_x': '1777.415791626', 'threshold_z': '3014.747045288', 'outward_x': '0.490143298', 'outward_z': '-0.871641869', 'shell_width': '12.868266491', 'shell_depth': '12.305655176', 'ground_storey_height': '3.823945775', 'upper_storey_height': '3.182357870', 'storeys': '3', 'door_width': '1.747733309', 'door_height': '2.805795910', 'door_local_x': '0.000000000', 'door_local_z': '6.152827588', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=265
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
