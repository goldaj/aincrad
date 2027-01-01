"""E09651 — Maison-atelier de montage de petites maquettes de pontons à deux poteaux ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09651', 'entrance_id': '109651', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+12', 'plan_x': '-2025.020000000', 'plan_z': '3300.240000000', 'game_x': '808.979980469', 'game_y': '0.000000000', 'game_z': '3082.239990234', 'angle_rad': '-0.508763472', 'sx': '1.442777800', 'sy': '1.055212855', 'sz': '1.142241352', 'threshold_x': '811.828662109', 'threshold_z': '3087.347567139', 'outward_x': '0.487097701', 'outward_z': '0.873347485', 'shell_width': '24.007822591', 'shell_depth': '11.696551444', 'ground_storey_height': '3.943330440', 'upper_storey_height': '3.281711980', 'storeys': '3', 'door_width': '3.260677828', 'door_height': '2.893393649', 'door_local_x': '0.000000000', 'door_local_z': '5.848275722', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
