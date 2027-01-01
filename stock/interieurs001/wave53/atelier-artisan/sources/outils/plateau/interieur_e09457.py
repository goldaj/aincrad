"""E09457 — Maison-atelier de boîtes à laine à deux bobines dressées ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E09457', 'entrance_id': '109457', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1422.550000000', 'plan_z': '3272.960000000', 'game_x': '4256.549804688', 'game_y': '0.030159999', 'game_z': '3054.959960938', 'angle_rad': '0.283790533', 'sx': '1.086666667', 'sy': '1.057528734', 'sz': '0.866379306', 'threshold_x': '4255.307778549', 'threshold_z': '3059.218392944', 'outward_x': '-0.279996567', 'outward_z': '0.960001001', 'shell_width': '18.082133347', 'shell_depth': '8.871724091', 'ground_storey_height': '4.049277523', 'upper_storey_height': '3.288914363', 'storeys': '2', 'door_width': '2.455866668', 'door_height': '2.899743789', 'door_local_x': '0.000000000', 'door_local_z': '4.435862045', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
