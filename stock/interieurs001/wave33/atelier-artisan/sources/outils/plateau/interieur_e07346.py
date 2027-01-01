"""E07346 — Maison-atelier de montage des petites bobines sur deux axes ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E07346', 'entrance_id': '107346', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1063.530000000', 'plan_z': '2923.310000000', 'game_x': '3897.530029297', 'game_y': '0.468759984', 'game_z': '2705.310058594', 'angle_rad': '2.990272610', 'sx': '1.296666696', 'sy': '1.081940770', 'sz': '1.104310383', 'threshold_x': '3896.677716675', 'threshold_z': '2699.720598755', 'outward_x': '-0.150743223', 'outward_z': '-0.988572952', 'shell_width': '21.576533818', 'shell_depth': '11.308138325', 'ground_storey_height': '3.885249306', 'upper_storey_height': '3.364835795', 'storeys': '3', 'door_width': '2.930466732', 'door_height': '2.966681592', 'door_local_x': '0.000000000', 'door_local_z': '5.654069163', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
