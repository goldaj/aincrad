"""E06922 — Atelier des carnets à étiquette de couverture ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06922', 'entrance_id': '106922', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2177.710000000', 'plan_z': '2848.610000000', 'game_x': '656.289978027', 'game_y': '0.560000002', 'game_z': '2630.610107422', 'angle_rad': '-0.023387412', 'sx': '0.924444464', 'sy': '0.992236018', 'sz': '0.893103460', 'threshold_x': '656.396911659', 'threshold_z': '2635.181546631', 'outward_x': '0.023385280', 'outward_z': '0.999726527', 'shell_width': '15.382755887', 'shell_depth': '9.145379433', 'ground_storey_height': '3.999703389', 'upper_storey_height': '3.085854017', 'storeys': '2', 'door_width': '2.089244489', 'door_height': '2.720711162', 'door_local_x': '0.000000000', 'door_local_z': '4.572689716', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
