"""E08650 — Maison-atelier de plateaux avec coupe et petit pain rond fendu ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08650', 'entrance_id': '108650', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2389.840000000', 'plan_z': '3154.290000000', 'game_x': '5223.839843750', 'game_y': '0.179999992', 'game_z': '2936.290039062', 'angle_rad': '-2.477145801', 'sx': '0.946111109', 'sy': '1.075069785', 'sz': '1.067241347', 'threshold_x': '5227.209245911', 'threshold_z': '2931.988244324', 'outward_x': '0.616623758', 'outward_z': '-0.787257989', 'shell_width': '15.743288850', 'shell_depth': '10.928551394', 'ground_storey_height': '4.017535787', 'upper_storey_height': '3.343467032', 'storeys': '3', 'door_width': '2.138211106', 'door_height': '2.947841351', 'door_local_x': '0.000000000', 'door_local_z': '5.464275697', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=237
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
