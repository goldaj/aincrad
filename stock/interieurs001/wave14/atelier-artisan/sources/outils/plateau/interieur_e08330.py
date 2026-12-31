"""E08330 — Atelier des petites bandes de réparation de botte ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E08330', 'entrance_id': '108330', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-957.020000000', 'plan_z': '3103.020000000', 'game_x': '1876.979980469', 'game_y': '0.249919996', 'game_z': '2885.020019531', 'angle_rad': '0.488692211', 'sx': '0.872777754', 'sy': '1.086728811', 'sz': '0.895689633', 'threshold_x': '1874.827016296', 'threshold_z': '2889.069156189', 'outward_x': '-0.469471581', 'outward_z': '0.882947583', 'shell_width': '14.523021822', 'shell_depth': '9.171861839', 'ground_storey_height': '4.061105568', 'upper_storey_height': '3.379726603', 'storeys': '3', 'door_width': '1.972477723', 'door_height': '2.979810400', 'door_local_x': '0.000000000', 'door_local_z': '4.585930920', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=327
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
