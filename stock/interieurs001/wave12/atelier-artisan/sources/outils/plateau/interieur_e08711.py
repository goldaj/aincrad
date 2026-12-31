"""E08711 — Atelier des médaillons lunaires abstraits ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E08711', 'entrance_id': '108711', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2441.780000000', 'plan_z': '3163.590000000', 'game_x': '5275.779785156', 'game_y': '0.167640001', 'game_z': '2945.590087891', 'angle_rad': '0.632681839', 'sx': '1.210555547', 'sy': '1.032266378', 'sz': '1.117241374', 'threshold_x': '5272.397330933', 'threshold_z': '2950.203173523', 'outward_x': '-0.591309636', 'outward_z': '0.806444613', 'shell_width': '20.143644294', 'shell_depth': '11.440551670', 'ground_storey_height': '3.857579456', 'upper_storey_height': '3.210348437', 'storeys': '3', 'door_width': '2.735855535', 'door_height': '2.830474410', 'door_local_x': '0.000000000', 'door_local_z': '5.720275835', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=353
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
