"""E08123 — Atelier des jardiniers de graines en sachets ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08123', 'entrance_id': '108123', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+11', 'plan_x': '599.390000000', 'plan_z': '3065.150000000', 'game_x': '3433.389892578', 'game_y': '0.291399986', 'game_z': '2847.149902344', 'angle_rad': '2.980324233', 'sx': '0.745000022', 'sy': '1.002361178', 'sz': '1.076724098', 'threshold_x': '3432.504696198', 'threshold_z': '2841.708607178', 'outward_x': '-0.160570298', 'outward_z': '-0.987024407', 'shell_width': '12.396800359', 'shell_depth': '11.025654759', 'ground_storey_height': '4.040517910', 'upper_storey_height': '3.117343265', 'storeys': '2', 'door_width': '1.683700049', 'door_height': '2.748474351', 'door_local_x': '0.000000000', 'door_local_z': '5.512827379', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
