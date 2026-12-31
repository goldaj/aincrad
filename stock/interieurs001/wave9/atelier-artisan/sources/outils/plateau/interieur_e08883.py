"""E08883 — Atelier des étuis de flacons de voyage ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08883', 'entrance_id': '108883', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '949.340000000', 'plan_z': '3190.660000000', 'game_x': '3783.340087891', 'game_y': '0.139359996', 'game_z': '2972.659912109', 'angle_rad': '2.564586815', 'sx': '0.746111107', 'sy': '1.168386340', 'sz': '0.862068953', 'threshold_x': '3780.932288818', 'threshold_z': '2968.960713196', 'outward_x': '-0.545516980', 'outward_z': '-0.838099770', 'shell_width': '12.415288813', 'shell_depth': '8.827586074', 'ground_storey_height': '4.195675347', 'upper_storey_height': '3.633681518', 'storeys': '3', 'door_width': '1.686211101', 'door_height': '3.203715345', 'door_local_x': '0.000000000', 'door_local_z': '4.413793037', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
