"""E05633 — Maison-atelier de glaçage de vases à panse côtelée ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05633', 'entrance_id': '105633', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '613.560000000', 'plan_z': '2634.250000000', 'game_x': '3447.560058594', 'game_y': '0.824999988', 'game_z': '2416.250000000', 'angle_rad': '-2.428625674', 'sx': '0.906111132', 'sy': '1.081062794', 'sz': '1.221551709', 'threshold_x': '3451.650906372', 'threshold_z': '2411.519060059', 'outward_x': '0.654080943', 'outward_z': '-0.756424564', 'shell_width': '15.077689241', 'shell_depth': '12.508689504', 'ground_storey_height': '4.039931660', 'upper_storey_height': '3.362105289', 'storeys': '3', 'door_width': '2.047811159', 'door_height': '2.964274180', 'door_local_x': '0.000000000', 'door_local_z': '6.254344752', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=73
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
