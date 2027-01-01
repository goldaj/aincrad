"""E09820 — Atelier des plateaux de chevet à poignée haute ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09820', 'entrance_id': '109820', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+12', 'plan_x': '-884.460000000', 'plan_z': '3325.740000000', 'game_x': '1949.540039062', 'game_y': '-0.030959999', 'game_z': '3107.739990234', 'angle_rad': '0.373500436', 'sx': '1.389444494', 'sy': '1.004109263', 'sz': '1.211206955', 'threshold_x': '1947.277299652', 'threshold_z': '3113.513820801', 'outward_x': '-0.364876762', 'outward_z': '0.931055824', 'shell_width': '23.120356377', 'shell_depth': '12.402759217', 'ground_storey_height': '4.047564441', 'upper_storey_height': '3.122779809', 'storeys': '2', 'door_width': '3.140144556', 'door_height': '2.753267600', 'door_local_x': '0.000000000', 'door_local_z': '6.201379609', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
