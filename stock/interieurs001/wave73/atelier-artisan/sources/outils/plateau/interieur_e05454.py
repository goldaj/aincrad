"""E05454 — Maison-atelier de poignées tournées à deux anneaux et pommeau ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E05454', 'entrance_id': '105454', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1147.600000000', 'plan_z': '2606.420000000', 'game_x': '3981.600097656', 'game_y': '0.859999955', 'game_z': '2388.419921875', 'angle_rad': '-0.128107166', 'sx': '0.903888915', 'sy': '1.090026498', 'sz': '0.993103437', 'threshold_x': '3982.249702606', 'threshold_z': '2393.462944946', 'outward_x': '0.127757049', 'outward_z': '0.991805493', 'shell_width': '15.040711539', 'shell_depth': '10.169379192', 'ground_storey_height': '3.914285154', 'upper_storey_height': '3.389982408', 'storeys': '3', 'door_width': '2.042788947', 'door_height': '2.988852657', 'door_local_x': '0.000000000', 'door_local_z': '5.084689596', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=44
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
