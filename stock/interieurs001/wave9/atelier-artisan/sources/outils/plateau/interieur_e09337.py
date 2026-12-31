"""E09337 — Atelier des petits drapelets de fête ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E09337', 'entrance_id': '109337', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1905.810000000', 'plan_z': '3256.940000000', 'game_x': '4739.810058594', 'game_y': '0.049999997', 'game_z': '3038.939941406', 'angle_rad': '0.420973407', 'sx': '1.271666723', 'sy': '1.116622329', 'sz': '1.184482754', 'threshold_x': '4737.331785126', 'threshold_z': '3044.475006714', 'outward_x': '-0.408649067', 'outward_z': '0.912691591', 'shell_width': '21.160534272', 'shell_depth': '12.129103403', 'ground_storey_height': '4.009790783', 'upper_storey_height': '3.472695442', 'storeys': '3', 'door_width': '2.873966794', 'door_height': '3.061778425', 'door_local_x': '0.000000000', 'door_local_z': '6.064551702', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
