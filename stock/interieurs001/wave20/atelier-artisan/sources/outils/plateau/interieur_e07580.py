"""E07580 — Atelier des jardinières de tiges sèches ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E07580', 'entrance_id': '107580', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1164.160000000', 'plan_z': '2963.280000000', 'game_x': '3998.159912109', 'game_y': '0.418879986', 'game_z': '2745.280029297', 'angle_rad': '-0.143640596', 'sx': '0.956666671', 'sy': '1.119179368', 'sz': '0.988793090', 'threshold_x': '3998.884611893', 'threshold_z': '2750.290512085', 'outward_x': '0.143147158', 'outward_z': '0.989701415', 'shell_width': '15.918933407', 'shell_depth': '10.125241241', 'ground_storey_height': '4.018973111', 'upper_storey_height': '3.480647835', 'storeys': '3', 'door_width': '2.162066677', 'door_height': '3.068789827', 'door_local_x': '0.000000000', 'door_local_z': '5.062620620', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
