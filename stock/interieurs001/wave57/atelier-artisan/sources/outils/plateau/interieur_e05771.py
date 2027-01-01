"""E05771 — Maison-atelier de suspensions à petite coupole ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05771', 'entrance_id': '105771', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2260.410000000', 'plan_z': '2658.030000000', 'game_x': '573.590026855', 'game_y': '0.789999962', 'game_z': '2440.030029297', 'angle_rad': '0.367915421', 'sx': '0.846666660', 'sy': '1.067775846', 'sz': '0.923275883', 'threshold_x': '571.889799500', 'threshold_z': '2444.440855408', 'outward_x': '-0.359671137', 'outward_z': '0.933079135', 'shell_width': '14.088533225', 'shell_depth': '9.454345042', 'ground_storey_height': '4.088513713', 'upper_storey_height': '3.320782880', 'storeys': '2', 'door_width': '1.913466652', 'door_height': '2.927841368', 'door_local_x': '0.000000000', 'door_local_z': '4.727172521', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
