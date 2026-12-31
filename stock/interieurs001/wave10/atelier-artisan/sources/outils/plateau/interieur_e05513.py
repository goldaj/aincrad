"""E05513 — Atelier des pièces de chaise tournées ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05513', 'entrance_id': '105513', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+09', 'plan_x': '2022.730000000', 'plan_z': '2615.820000000', 'game_x': '4856.729980469', 'game_y': '0.848719954', 'game_z': '2397.820068359', 'angle_rad': '0.213453777', 'sx': '0.823888870', 'sy': '0.957780898', 'sz': '1.219827529', 'threshold_x': '4855.406951752', 'threshold_z': '2403.923843994', 'outward_x': '-0.211836550', 'outward_z': '0.977305109', 'shell_width': '13.709510793', 'shell_depth': '12.491033902', 'ground_storey_height': '3.860814798', 'upper_storey_height': '2.978698592', 'storeys': '2', 'door_width': '1.861988846', 'door_height': '2.626235221', 'door_local_x': '0.000000000', 'door_local_z': '6.245516951', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
