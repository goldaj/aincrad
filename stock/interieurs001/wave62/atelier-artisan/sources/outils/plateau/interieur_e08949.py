"""E08949 — Maison-atelier de figurines de petits cygnes à cou courbe ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E08949', 'entrance_id': '108949', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-1003.870000000', 'plan_z': '3200.830000000', 'game_x': '1830.130004883', 'game_y': '0.119999997', 'game_z': '2982.830078125', 'angle_rad': '0.484677928', 'sx': '1.108888898', 'sy': '1.108073711', 'sz': '1.222413816', 'threshold_x': '1827.213902588', 'threshold_z': '2988.367984619', 'outward_x': '-0.465923407', 'outward_z': '0.884825056', 'shell_width': '18.451911261', 'shell_depth': '12.517517475', 'ground_storey_height': '4.140871459', 'upper_storey_height': '3.446109242', 'storeys': '3', 'door_width': '2.506088909', 'door_height': '3.038338117', 'door_local_x': '0.000000000', 'door_local_z': '6.258758737', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=278
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
