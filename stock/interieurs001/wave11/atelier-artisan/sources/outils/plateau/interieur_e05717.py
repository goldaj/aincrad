"""E05717 — Atelier des pieds de petites lampes ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E05717', 'entrance_id': '105717', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-340.440000000', 'plan_z': '2648.730000000', 'game_x': '2493.560058594', 'game_y': '0.810000002', 'game_z': '2430.729980469', 'angle_rad': '0.591143012', 'sx': '0.954999973', 'sy': '0.986204922', 'sz': '0.887068965', 'threshold_x': '2491.028869934', 'threshold_z': '2434.501050415', 'outward_x': '-0.557310435', 'outward_z': '0.830304209', 'shell_width': '15.891199555', 'shell_depth': '9.083586202', 'ground_storey_height': '3.975392041', 'upper_storey_height': '3.067097308', 'storeys': '2', 'door_width': '2.158299940', 'door_height': '2.704173897', 'door_local_x': '0.000000000', 'door_local_z': '4.541793101', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
