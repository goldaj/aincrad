"""E08074 — Maison-atelier de petits gâteaux à trois fruits sur un cercle ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E08074', 'entrance_id': '108074', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2334.530000000', 'plan_z': '3057.030000000', 'game_x': '5168.529785156', 'game_y': '0.299999982', 'game_z': '2839.030029297', 'angle_rad': '-2.541548434', 'sx': '1.023333334', 'sy': '1.045925975', 'sz': '1.221551697', 'threshold_x': '5172.061481934', 'threshold_z': '2833.868251953', 'outward_x': '0.564678969', 'outward_z': '-0.825310646', 'shell_width': '17.028266683', 'shell_depth': '12.508689376', 'ground_storey_height': '3.755920176', 'upper_storey_height': '3.252829782', 'storeys': '3', 'door_width': '2.312733336', 'door_height': '2.867929023', 'door_local_x': '0.000000000', 'door_local_z': '6.254344688', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=232
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
