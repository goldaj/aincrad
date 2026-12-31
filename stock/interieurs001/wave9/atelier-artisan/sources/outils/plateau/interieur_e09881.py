"""E09881 — Atelier des petits paniers à couture ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E09881', 'entrance_id': '109881', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+12', 'plan_x': '1337.330000000', 'plan_z': '3336.200000000', 'game_x': '4171.330078125', 'game_y': '-0.049999997', 'game_z': '3118.199951172', 'angle_rad': '-2.750115312', 'sx': '0.778888896', 'sy': '0.985679388', 'sz': '0.950862083', 'threshold_x': '4173.187642975', 'threshold_z': '3113.699850464', 'outward_x': '0.381554407', 'outward_z': '-0.924346382', 'shell_width': '12.960711230', 'shell_depth': '9.736827729', 'ground_storey_height': '3.973273613', 'upper_storey_height': '3.065462897', 'storeys': '2', 'door_width': '1.760288905', 'door_height': '2.702732882', 'door_local_x': '0.000000000', 'door_local_z': '4.868413864', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=403
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
