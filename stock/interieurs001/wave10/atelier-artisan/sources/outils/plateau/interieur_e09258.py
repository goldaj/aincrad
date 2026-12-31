"""E09258 — Atelier des paniers à linge miniature ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E09258', 'entrance_id': '109258', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2093.560000000', 'plan_z': '3244.770000000', 'game_x': '4927.560058594', 'game_y': '0.062919997', 'game_z': '3026.770019531', 'angle_rad': '2.655867517', 'sx': '1.052222233', 'sy': '1.030616999', 'sz': '1.239655125', 'threshold_x': '4924.596947327', 'threshold_z': '3021.157104492', 'outward_x': '-0.466849747', 'outward_z': '-0.884336652', 'shell_width': '17.508977961', 'shell_depth': '12.694068476', 'ground_storey_height': '3.851415724', 'upper_storey_height': '3.205218866', 'storeys': '3', 'door_width': '2.378022247', 'door_height': '2.825951810', 'door_local_x': '0.000000000', 'door_local_z': '6.347034238', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
