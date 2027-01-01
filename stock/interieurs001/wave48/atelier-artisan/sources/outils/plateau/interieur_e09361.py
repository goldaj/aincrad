"""E09361 — Maison-atelier de montage des broches à trois perles et feuille ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09361', 'entrance_id': '109361', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+11', 'plan_x': '-1663.500000000', 'plan_z': '3260.220000000', 'game_x': '1170.500000000', 'game_y': '0.049999997', 'game_z': '3042.219970703', 'angle_rad': '-2.995683138', 'sx': '0.750555580', 'sy': '1.141020656', 'sz': '0.942241405', 'threshold_x': '1171.201412811', 'threshold_z': '3037.446957092', 'outward_x': '0.145392341', 'outward_z': '-0.989374078', 'shell_width': '12.489244847', 'shell_depth': '9.648551987', 'ground_storey_height': '4.097405174', 'upper_storey_height': '3.548574239', 'storeys': '3', 'door_width': '1.696255610', 'door_height': '3.128678638', 'door_local_x': '0.000000000', 'door_local_z': '4.824275993', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
