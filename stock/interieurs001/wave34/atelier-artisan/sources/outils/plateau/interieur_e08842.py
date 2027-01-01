"""E08842 — Maison-atelier de montage des petites broches à quatre pétales ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08842', 'entrance_id': '108842', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1311.910000000', 'plan_z': '3184.220000000', 'game_x': '1522.089965820', 'game_y': '0.145119995', 'game_z': '2966.219970703', 'angle_rad': '2.868448600', 'sx': '1.052777731', 'sy': '1.085667491', 'sz': '1.003448288', 'threshold_x': '1520.704030762', 'threshold_z': '2961.272781067', 'outward_x': '-0.269760261', 'outward_z': '-0.962927516', 'shell_width': '17.518221444', 'shell_depth': '10.275310464', 'ground_storey_height': '4.157020823', 'upper_storey_height': '3.376425897', 'storeys': '2', 'door_width': '2.379277672', 'door_height': '2.976900260', 'door_local_x': '0.000000000', 'door_local_z': '5.137655232', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
