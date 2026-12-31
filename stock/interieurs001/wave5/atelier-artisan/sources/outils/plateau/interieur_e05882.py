"""E05882 — Herbes à suspendre ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E05882', 'entrance_id': '105882', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+09', 'plan_x': '784.610000000', 'plan_z': '2676.220000000', 'game_x': '3618.610107422', 'game_y': '0.769999981', 'game_z': '2458.219970703', 'angle_rad': '-0.524820490', 'sx': '1.366111143', 'sy': '0.953812063', 'sz': '0.868965512', 'threshold_x': '3620.839364929', 'threshold_z': '2462.070286560', 'outward_x': '0.501057662', 'outward_z': '0.865413900', 'shell_width': '22.732089419', 'shell_depth': '8.898206838', 'ground_storey_height': '3.923982826', 'upper_storey_height': '2.966355515', 'storeys': '2', 'door_width': '2.538234504', 'door_height': '2.545724395', 'door_local_x': '0.000000000', 'door_local_z': '4.449103419', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
