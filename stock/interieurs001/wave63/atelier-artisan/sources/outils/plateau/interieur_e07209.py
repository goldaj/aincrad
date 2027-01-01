"""E07209 — Maison-atelier de pots à fleur à deux feuilles en spirale ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E07209', 'entrance_id': '107209', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1280.100000000', 'plan_z': '2899.820000000', 'game_x': '1553.900024414', 'game_y': '0.500000000', 'game_z': '2681.820068359', 'angle_rad': '2.749417156', 'sx': '1.108333317', 'sy': '1.071071029', 'sz': '1.060344809', 'threshold_x': '1551.825075836', 'threshold_z': '2676.803271179', 'outward_x': '-0.382199652', 'outward_z': '-0.924079773', 'shell_width': '18.442666390', 'shell_depth': '10.857930843', 'ground_storey_height': '4.002592434', 'upper_storey_height': '3.331030899', 'storeys': '3', 'door_width': '2.504833296', 'door_height': '2.936876761', 'door_local_x': '0.000000000', 'door_local_z': '5.428965422', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
