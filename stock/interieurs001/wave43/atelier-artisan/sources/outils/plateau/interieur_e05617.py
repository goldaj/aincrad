"""E05617 — Maison-atelier de montage de dessous-de-plat à trois anneaux ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E05617', 'entrance_id': '105617', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '2004.580000000', 'plan_z': '2631.800000000', 'game_x': '4838.580078125', 'game_y': '0.829999983', 'game_z': '2413.800048828', 'angle_rad': '-2.838079900', 'sx': '0.719444454', 'sy': '0.967629373', 'sz': '0.925000022', 'threshold_x': '4839.995546570', 'threshold_z': '2409.280519409', 'outward_x': '0.298874238', 'outward_z': '-0.954292507', 'shell_width': '11.971555716', 'shell_depth': '9.472000230', 'ground_storey_height': '3.474757079', 'upper_storey_height': '3.009327350', 'storeys': '3', 'door_width': '1.625944466', 'door_height': '2.653239741', 'door_local_x': '0.000000000', 'door_local_z': '4.736000115', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
