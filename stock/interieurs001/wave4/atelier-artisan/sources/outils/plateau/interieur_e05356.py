"""E05356 — Cartes d’invitation les soirs de fête ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E05356', 'entrance_id': '105356', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '902.870000000', 'plan_z': '2590.630000000', 'game_x': '3736.870117188', 'game_y': '0.879999995', 'game_z': '2372.629882812', 'angle_rad': '-0.562519601', 'sx': '1.027777765', 'sy': '1.044693589', 'sz': '1.118965522', 'threshold_x': '3739.925558472', 'threshold_z': '2377.476211853', 'outward_x': '0.533319254', 'outward_z': '0.845914046', 'shell_width': '17.102222008', 'shell_depth': '11.458206947', 'ground_storey_height': '4.131763145', 'upper_storey_height': '3.248997062', 'storeys': '2', 'door_width': '1.909611087', 'door_height': '2.788287190', 'door_local_x': '0.000000000', 'door_local_z': '5.729103474', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=54
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
