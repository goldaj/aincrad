"""E06883 — Maison-atelier de petits compotiers à deux anneaux ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06883', 'entrance_id': '106883', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1726.780000000', 'plan_z': '2842.400000000', 'game_x': '1107.219970703', 'game_y': '0.569999993', 'game_z': '2624.399902344', 'angle_rad': '0.586779716', 'sx': '1.018333330', 'sy': '1.143370986', 'sz': '1.206896543', 'threshold_x': '1103.798596191', 'threshold_z': '2629.545587158', 'outward_x': '-0.553682278', 'outward_z': '0.832728008', 'shell_width': '16.945066607', 'shell_depth': '12.358620596', 'ground_storey_height': '4.105845211', 'upper_storey_height': '3.555883766', 'storeys': '3', 'door_width': '2.301433325', 'door_height': '3.135123244', 'door_local_x': '0.000000000', 'door_local_z': '6.179310298', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
