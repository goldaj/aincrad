"""E05314 — Atelier des petits supports de tasse à trois pieds ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E05314', 'entrance_id': '105314', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+09', 'plan_x': '1290.720000000', 'plan_z': '2584.880000000', 'game_x': '4124.720214844', 'game_y': '0.882479966', 'game_z': '2366.879882812', 'angle_rad': '2.958333082', 'sx': '1.306111077', 'sy': '1.053323627', 'sz': '1.221551768', 'threshold_x': '4123.580451050', 'threshold_z': '2360.730267334', 'outward_x': '-0.182235526', 'outward_z': '-0.983254908', 'shell_width': '21.733688328', 'shell_depth': '12.508690106', 'ground_storey_height': '4.033176166', 'upper_storey_height': '3.275836478', 'storeys': '2', 'door_width': '2.951811035', 'door_height': '2.888213384', 'door_local_x': '0.000000000', 'door_local_z': '6.254345053', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=87
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
