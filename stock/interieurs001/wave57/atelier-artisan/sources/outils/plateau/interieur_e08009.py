"""E08009 — Maison-atelier de pains ovales à deux incisions parallèles courbes ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E08009', 'entrance_id': '108009', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2177.900000000', 'plan_z': '3044.670000000', 'game_x': '656.099975586', 'game_y': '0.313320011', 'game_z': '2826.669921875', 'angle_rad': '-3.114016451', 'sx': '1.301666673', 'sy': '1.075644851', 'sz': '1.072413837', 'threshold_x': '656.251370668', 'threshold_z': '2821.181250610', 'outward_x': '0.027572708', 'outward_z': '-0.999619801', 'shell_width': '21.659733430', 'shell_depth': '10.981517695', 'ground_storey_height': '4.118644133', 'upper_storey_height': '3.345255486', 'storeys': '2', 'door_width': '2.941766680', 'door_height': '2.949418181', 'door_local_x': '0.000000000', 'door_local_z': '5.490758848', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
