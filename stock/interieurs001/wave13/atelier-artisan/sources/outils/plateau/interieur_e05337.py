"""E05337 — Atelier des cuillères à long manche ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E05337', 'entrance_id': '105337', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+10_+09', 'plan_x': '-177.410000000', 'plan_z': '2587.690000000', 'game_x': '2656.590087891', 'game_y': '0.879999995', 'game_z': '2369.689941406', 'angle_rad': '0.625176929', 'sx': '1.249444425', 'sy': '1.125514627', 'sz': '0.912068984', 'threshold_x': '2653.857134705', 'threshold_z': '2373.476488037', 'outward_x': '-0.585240747', 'outward_z': '0.810859586', 'shell_width': '20.790755232', 'shell_depth': '9.339586394', 'ground_storey_height': '4.041723024', 'upper_storey_height': '3.500350488', 'storeys': '3', 'door_width': '2.823744401', 'door_height': '3.086161106', 'door_local_x': '0.000000000', 'door_local_z': '4.669793197', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=24
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
