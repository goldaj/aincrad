"""E05625 — Maison-atelier de montage des petits étaux à traverse coulissante ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05625', 'entrance_id': '105625', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-617.460000000', 'plan_z': '2633.670000000', 'game_x': '2216.540039062', 'game_y': '0.827319980', 'game_z': '2415.669921875', 'angle_rad': '0.587826887', 'sx': '0.787777770', 'sy': '0.978369892', 'sz': '1.000862083', 'threshold_x': '2213.698274841', 'threshold_z': '2419.934191284', 'outward_x': '-0.554553983', 'outward_z': '0.832147751', 'shell_width': '13.108622090', 'shell_depth': '10.248827735', 'ground_storey_height': '3.746178315', 'upper_storey_height': '3.042730363', 'storeys': '2', 'door_width': '1.780377760', 'door_height': '2.682690243', 'door_local_x': '0.000000000', 'door_local_z': '5.124413867', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
