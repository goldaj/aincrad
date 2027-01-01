"""E07265 — Maison-atelier de pots à tiges torsadées ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07265', 'entrance_id': '107265', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1892.620000000', 'plan_z': '2909.950000000', 'game_x': '941.380004883', 'game_y': '0.479999989', 'game_z': '2691.949951172', 'angle_rad': '0.632507309', 'sx': '0.850000023', 'sy': '1.064597964', 'sz': '0.857758597', 'threshold_x': '938.783754272', 'threshold_z': '2695.492086487', 'outward_x': '-0.591168878', 'outward_z': '0.806547802', 'shell_width': '14.144000384', 'shell_depth': '8.783448029', 'ground_storey_height': '3.822971290', 'upper_storey_height': '3.310899669', 'storeys': '3', 'door_width': '1.921000052', 'door_height': '2.919127618', 'door_local_x': '0.000000000', 'door_local_z': '4.391724015', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
