"""E08695 — Maison-atelier de petites gaines à insert géométrique ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08695', 'entrance_id': '108695', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1595.470000000', 'plan_z': '3161.250000000', 'game_x': '1238.530029297', 'game_y': '0.170000002', 'game_z': '2943.250000000', 'angle_rad': '0.207345119', 'sx': '0.860555532', 'sy': '1.011790633', 'sz': '1.097413819', 'threshold_x': '1237.373337021', 'threshold_z': '2948.748410034', 'outward_x': '-0.205862612', 'outward_z': '0.978580904', 'shell_width': '14.319644058', 'shell_depth': '11.237517506', 'ground_storey_height': '3.874146335', 'upper_storey_height': '3.146668869', 'storeys': '2', 'door_width': '1.944855503', 'door_height': '2.774329916', 'door_local_x': '0.000000000', 'door_local_z': '5.618758753', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=293
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
