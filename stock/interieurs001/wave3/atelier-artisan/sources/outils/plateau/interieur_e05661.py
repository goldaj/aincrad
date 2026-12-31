"""E05661 — Arrosoirs et outils du jardin ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E05661', 'entrance_id': '105661', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-789.990000000', 'plan_z': '2639.660000000', 'game_x': '2044.010009766', 'game_y': '0.819999993', 'game_z': '2421.659912109', 'angle_rad': '-2.712939795', 'sx': '1.316666696', 'sy': '1.113414645', 'sz': '0.948275848', 'threshold_x': '2046.028042450', 'threshold_z': '2417.244004211', 'outward_x': '0.415645919', 'outward_z': '-0.909526509', 'shell_width': '21.909333827', 'shell_depth': '9.710344686', 'ground_storey_height': '4.160830529', 'upper_storey_height': '3.462719547', 'storeys': '3', 'door_width': '2.975666734', 'door_height': '3.052982957', 'door_local_x': '0.000000000', 'door_local_z': '4.855172343', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
