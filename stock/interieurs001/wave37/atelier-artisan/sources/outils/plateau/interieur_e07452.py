"""E07452 — Maison-atelier de montage des petits supports de plantes à trois croisillons ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E07452', 'entrance_id': '107452', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+10', 'plan_x': '324.530000000', 'plan_z': '2939.730000000', 'game_x': '3158.530029297', 'game_y': '0.449999988', 'game_z': '2721.729980469', 'angle_rad': '2.633527311', 'sx': '0.898888874', 'sy': '1.057524085', 'sz': '0.937931050', 'threshold_x': '3156.193813934', 'threshold_z': '2717.534353027', 'outward_x': '-0.486487873', 'outward_z': '-0.873687329', 'shell_width': '14.957510858', 'shell_depth': '9.604413953', 'ground_storey_height': '3.951967506', 'upper_storey_height': '3.288899904', 'storeys': '3', 'door_width': '2.031488854', 'door_height': '2.899731041', 'door_local_x': '0.000000000', 'door_local_z': '4.802206977', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
