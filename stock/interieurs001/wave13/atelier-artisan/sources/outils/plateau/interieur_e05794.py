"""E05794 — Atelier des petits porte-bougies multiples ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E05794', 'entrance_id': '105794', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-958.790000000', 'plan_z': '2661.850000000', 'game_x': '1875.209960938', 'game_y': '0.789999962', 'game_z': '2443.850097656', 'angle_rad': '-0.664795923', 'sx': '1.358888852', 'sy': '1.070313215', 'sz': '0.916379329', 'threshold_x': '1878.104363708', 'threshold_z': '2447.542793579', 'outward_x': '0.616898528', 'outward_z': '0.787042696', 'shell_width': '22.611910491', 'shell_depth': '9.383724331', 'ground_storey_height': '4.098229301', 'upper_storey_height': '3.328674099', 'storeys': '2', 'door_width': '3.071088805', 'door_height': '2.934798836', 'door_local_x': '0.000000000', 'door_local_z': '4.691862165', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
