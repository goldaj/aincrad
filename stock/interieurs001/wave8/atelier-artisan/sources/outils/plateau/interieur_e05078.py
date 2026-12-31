"""E05078 — Atelier des tabourets de cuisine ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E05078', 'entrance_id': '105078', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1055.370000000', 'plan_z': '2546.760000000', 'game_x': '1778.630004883', 'game_y': '0.930000007', 'game_z': '2328.760009766', 'angle_rad': '-0.760265420', 'sx': '1.330555566', 'sy': '1.160375834', 'sz': '1.177586183', 'threshold_x': '1782.784838257', 'threshold_z': '2333.129118347', 'outward_x': '0.689113807', 'outward_z': '0.724653132', 'shell_width': '22.140444618', 'shell_depth': '12.058482519', 'ground_storey_height': '4.166909618', 'upper_storey_height': '3.608768842', 'storeys': '3', 'door_width': '3.007055579', 'door_height': '3.181750535', 'door_local_x': '0.000000000', 'door_local_z': '6.029241259', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=34
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
