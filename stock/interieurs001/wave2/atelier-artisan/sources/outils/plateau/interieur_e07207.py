"""E07207 — Cadrans solaires des jardins ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07207', 'entrance_id': '107207', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+10', 'plan_x': '317.020000000', 'plan_z': '2899.160000000', 'game_x': '3151.020019531', 'game_y': '0.500000000', 'game_z': '2681.159912109', 'angle_rad': '2.679778533', 'sx': '1.247222186', 'sy': '1.002872348', 'sz': '1.006896550', 'threshold_x': '3148.722952881', 'threshold_z': '2676.544642944', 'outward_x': '-0.445572923', 'outward_z': '-0.895245648', 'shell_width': '20.753777181', 'shell_depth': '10.310620672', 'ground_storey_height': '3.991431944', 'upper_storey_height': '3.118933002', 'storeys': '2', 'door_width': '2.317338822', 'door_height': '2.676666296', 'door_local_x': '0.000000000', 'door_local_z': '5.155310336', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=150
ROLE_INDEX=32
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
