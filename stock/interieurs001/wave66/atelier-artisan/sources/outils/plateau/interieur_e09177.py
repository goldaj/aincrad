"""E09177 — Maison-atelier de petits étuis à fermoir rectangulaire ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09177', 'entrance_id': '109177', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1328.360000000', 'plan_z': '3233.110000000', 'game_x': '1505.640014648', 'game_y': '0.079999998', 'game_z': '3015.110107422', 'angle_rad': '-0.298451297', 'sx': '1.352777770', 'sy': '1.077564359', 'sz': '1.254310403', 'threshold_x': '1507.528361969', 'threshold_z': '3021.248276367', 'outward_x': '0.294040321', 'outward_z': '0.955793016', 'shell_width': '22.510222092', 'shell_depth': '12.844138524', 'ground_storey_height': '3.869533612', 'upper_storey_height': '3.351225156', 'storeys': '3', 'door_width': '3.057277760', 'door_height': '2.954681472', 'door_local_x': '0.000000000', 'door_local_z': '6.422069262', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
