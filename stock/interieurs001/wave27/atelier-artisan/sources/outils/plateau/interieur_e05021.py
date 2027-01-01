"""E05021 — Maison-atelier d’assemblage de cadres de miroir à socle ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05021', 'entrance_id': '105021', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2199.210000000', 'plan_z': '2538.360000000', 'game_x': '5033.209960938', 'game_y': '0.939999998', 'game_z': '2320.360107422', 'angle_rad': '0.197920338', 'sx': '1.236111097', 'sy': '0.962177634', 'sz': '0.852586182', 'threshold_x': '5032.351620483', 'threshold_z': '2324.640128784', 'outward_x': '-0.196630696', 'outward_z': '0.980477623', 'shell_width': '20.568888649', 'shell_depth': '8.730482506', 'ground_storey_height': '3.684178162', 'upper_storey_height': '2.992372442', 'storeys': '2', 'door_width': '2.793611078', 'door_height': '2.638291073', 'door_local_x': '0.000000000', 'door_local_z': '4.365241253', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
