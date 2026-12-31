"""E06174 — Atelier des bandes de ceinture tissées ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06174', 'entrance_id': '106174', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1767.020000000', 'plan_z': '2724.630000000', 'game_x': '1066.979980469', 'game_y': '0.713479996', 'game_z': '2506.629882812', 'angle_rad': '-2.533868992', 'sx': '1.049999995', 'sy': '0.960734069', 'sz': '1.052586216', 'threshold_x': '1070.057238159', 'threshold_z': '2502.205585327', 'outward_x': '0.571000181', 'outward_z': '-0.820949933', 'shell_width': '17.471999914', 'shell_depth': '10.778482849', 'ground_storey_height': '3.872719034', 'upper_storey_height': '2.987882956', 'storeys': '2', 'door_width': '2.372999988', 'door_height': '2.634332818', 'door_local_x': '0.000000000', 'door_local_z': '5.389241425', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
