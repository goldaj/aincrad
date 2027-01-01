"""E06150 — Maison-atelier de glaçage des gobelets galbés à anneau ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06150', 'entrance_id': '106150', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+09', 'plan_x': '-2294.130000000', 'plan_z': '2719.650000000', 'game_x': '539.869995117', 'game_y': '0.719999969', 'game_z': '2501.649902344', 'angle_rad': '-2.853787862', 'sx': '1.292777819', 'sy': '1.007705808', 'sz': '0.898275861', 'threshold_x': '541.175460968', 'threshold_z': '2497.239897156', 'outward_x': '0.283847993', 'outward_z': '-0.958869291', 'shell_width': '21.511822900', 'shell_depth': '9.198344818', 'ground_storey_height': '3.858505538', 'upper_storey_height': '3.133965062', 'storeys': '2', 'door_width': '2.921677870', 'door_height': '2.763129325', 'door_local_x': '0.000000000', 'door_local_z': '4.599172409', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
