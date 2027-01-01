"""E09310 — Maison-atelier de maquettes de porches à deux cintres et chevrons ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09310', 'entrance_id': '109310', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1936.040000000', 'plan_z': '3252.730000000', 'game_x': '897.960021973', 'game_y': '0.059999999', 'game_z': '3034.729980469', 'angle_rad': '-0.515395731', 'sx': '1.136111113', 'sy': '1.019770026', 'sz': '1.188793156', 'threshold_x': '900.959990845', 'threshold_z': '3040.025935669', 'outward_x': '0.492879213', 'outward_z': '0.870097743', 'shell_width': '18.904888926', 'shell_depth': '12.173241921', 'ground_storey_height': '3.810880588', 'upper_storey_height': '3.171484782', 'storeys': '3', 'door_width': '2.567611116', 'door_height': '2.796209412', 'door_local_x': '0.000000000', 'door_local_z': '6.086620960', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
