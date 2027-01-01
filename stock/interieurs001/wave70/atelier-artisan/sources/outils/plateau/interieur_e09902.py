"""E09902 — Maison-atelier de plateaux de collation avec coupe et deux pâtisseries ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E09902', 'entrance_id': '109902', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+12', 'plan_x': '1064.160000000', 'plan_z': '3339.890000000', 'game_x': '3898.159912109', 'game_y': '-0.049999997', 'game_z': '3121.889892578', 'angle_rad': '-0.568977326', 'sx': '1.118888876', 'sy': '0.981401145', 'sz': '1.080172397', 'threshold_x': '3901.139574585', 'threshold_z': '3126.549060974', 'outward_x': '0.538770776', 'outward_z': '0.842452402', 'shell_width': '18.618310892', 'shell_depth': '11.060965349', 'ground_storey_height': '3.667496081', 'upper_storey_height': '3.052157562', 'storeys': '3', 'door_width': '2.528688859', 'door_height': '2.691001941', 'door_local_x': '0.000000000', 'door_local_z': '5.530482674', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=316
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
