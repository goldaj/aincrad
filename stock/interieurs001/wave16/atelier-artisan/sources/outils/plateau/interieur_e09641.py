"""E09641 — Atelier des casiers pour linge de bain ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09641', 'entrance_id': '109641', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+12', 'plan_x': '-2505.080000000', 'plan_z': '3298.320000000', 'game_x': '328.920013428', 'game_y': '0.000000000', 'game_z': '3080.320068359', 'angle_rad': '-2.845584805', 'sx': '1.104999942', 'sy': '1.154698730', 'sz': '1.020689638', 'threshold_x': '330.444438477', 'threshold_z': '3075.321420288', 'outward_x': '0.291704014', 'outward_z': '-0.956508635', 'shell_width': '18.387199039', 'shell_depth': '10.451861895', 'ground_storey_height': '4.146523138', 'upper_storey_height': '3.591113049', 'storeys': '3', 'door_width': '2.497299870', 'door_height': '3.166183916', 'door_local_x': '0.000000000', 'door_local_z': '5.225930948', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=346
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
