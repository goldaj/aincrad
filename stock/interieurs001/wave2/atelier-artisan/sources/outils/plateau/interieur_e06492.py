"""E06492 — Lanternes des guetteurs ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E06492', 'entrance_id': '106492', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+09', 'plan_x': '-975.560000000', 'plan_z': '2776.320000000', 'game_x': '1858.439941406', 'game_y': '0.646719992', 'game_z': '2558.320068359', 'angle_rad': '0.507367222', 'sx': '1.323333337', 'sy': '1.030403852', 'sz': '1.091379345', 'threshold_x': '1855.724923096', 'threshold_z': '2563.204009399', 'outward_x': '-0.485877815', 'outward_z': '0.874026744', 'shell_width': '22.020266736', 'shell_depth': '11.175724497', 'ground_storey_height': '3.856801620', 'upper_storey_height': '3.204555981', 'storeys': '3', 'door_width': '2.854430009', 'door_height': '2.750147882', 'door_local_x': '0.000000000', 'door_local_z': '5.587862249', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
