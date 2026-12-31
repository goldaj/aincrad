"""E08023 — Atelier des petits tuteurs en treillis ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E08023', 'entrance_id': '108023', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1182.580000000', 'plan_z': '3047.210000000', 'game_x': '1651.420043945', 'game_y': '0.310000002', 'game_z': '2829.209960938', 'angle_rad': '-0.146956719', 'sx': '0.806666678', 'sy': '1.037696838', 'sz': '1.031034534', 'threshold_x': '1652.193023987', 'threshold_z': '2834.431958008', 'outward_x': '0.146428337', 'outward_z': '0.989221281', 'shell_width': '13.422933528', 'shell_depth': '10.557793623', 'ground_storey_height': '3.973341194', 'upper_storey_height': '3.227237167', 'storeys': '2', 'door_width': '1.823066693', 'door_height': '2.845364731', 'door_local_x': '0.000000000', 'door_local_z': '5.278896812', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
