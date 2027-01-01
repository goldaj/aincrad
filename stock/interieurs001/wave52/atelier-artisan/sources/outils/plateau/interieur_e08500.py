"""E08500 — Maison-atelier de petits étuis à fermeture en T ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08500', 'entrance_id': '108500', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2072.640000000', 'plan_z': '3130.650000000', 'game_x': '761.359985352', 'game_y': '0.209999993', 'game_z': '2912.649902344', 'angle_rad': '-0.547160706', 'sx': '1.389444435', 'sy': '1.073795557', 'sz': '0.847413812', 'threshold_x': '763.617287750', 'threshold_z': '2916.355224609', 'outward_x': '0.520264558', 'outward_z': '0.854005146', 'shell_width': '23.120355400', 'shell_depth': '8.677517436', 'ground_storey_height': '4.111563188', 'upper_storey_height': '3.339504182', 'storeys': '2', 'door_width': '3.140144423', 'door_height': '2.944347417', 'door_local_x': '0.000000000', 'door_local_z': '4.338758718', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
