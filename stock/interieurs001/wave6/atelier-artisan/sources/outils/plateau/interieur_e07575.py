"""E07575 — Pochettes de correspondance ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E07575', 'entrance_id': '107575', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1079.410000000', 'plan_z': '2961.710000000', 'game_x': '3913.409912109', 'game_y': '0.419999987', 'game_z': '2743.709960938', 'angle_rad': '3.021164932', 'sx': '0.841666657', 'sy': '1.014967561', 'sz': '1.237068908', 'threshold_x': '3912.648990250', 'threshold_z': '2737.422041626', 'outward_x': '-0.120136843', 'outward_z': '-0.992757341', 'shell_width': '14.005333169', 'shell_depth': '12.667585618', 'ground_storey_height': '4.091334237', 'upper_storey_height': '3.156549114', 'storeys': '2', 'door_width': '1.902166644', 'door_height': '2.783041052', 'door_local_x': '0.000000000', 'door_local_z': '6.333792809', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
