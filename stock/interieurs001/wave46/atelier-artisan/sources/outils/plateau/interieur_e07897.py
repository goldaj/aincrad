"""E07897 — Maison-atelier de montage des petits supports de végétaux à treillis oblique ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E07897', 'entrance_id': '107897', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2220.410000000', 'plan_z': '3023.880000000', 'game_x': '613.590026855', 'game_y': '0.340000004', 'game_z': '2805.879882812', 'angle_rad': '3.100053817', 'sx': '0.705555557', 'sy': '0.967020035', 'sz': '1.048275883', 'threshold_x': '613.367144871', 'threshold_z': '2800.517340088', 'outward_x': '-0.041526892', 'outward_z': '-0.999137387', 'shell_width': '11.740444466', 'shell_depth': '10.734345039', 'ground_storey_height': '3.472568945', 'upper_storey_height': '3.007432308', 'storeys': '3', 'door_width': '1.594555559', 'door_height': '2.651568935', 'door_local_x': '0.000000000', 'door_local_z': '5.367172519', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
