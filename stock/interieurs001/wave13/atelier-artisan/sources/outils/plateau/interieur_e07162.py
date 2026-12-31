"""E07162 — Atelier des bourses à cordon textile ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07162', 'entrance_id': '107162', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+10', 'plan_x': '-1585.810000000', 'plan_z': '2891.580000000', 'game_x': '1248.189941406', 'game_y': '0.509999990', 'game_z': '2673.580078125', 'angle_rad': '-2.822895538', 'sx': '1.232222272', 'sy': '1.088426471', 'sz': '1.089655207', 'threshold_x': '1249.938017731', 'threshold_z': '2668.281978760', 'outward_x': '0.313329550', 'outward_z': '-0.949644456', 'shell_width': '20.504178598', 'shell_depth': '11.158069317', 'ground_storey_height': '4.167584957', 'upper_storey_height': '3.385006324', 'storeys': '2', 'door_width': '2.784822334', 'door_height': '2.984465383', 'door_local_x': '0.000000000', 'door_local_z': '5.579034658', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
