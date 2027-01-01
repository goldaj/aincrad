"""E05132 — Maison-atelier de montage de petits escabeaux de rayonnage ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05132', 'entrance_id': '105132', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+10_+09', 'plan_x': '-188.890000000', 'plan_z': '2555.220000000', 'game_x': '2645.110107422', 'game_y': '0.921119988', 'game_z': '2337.219970703', 'angle_rad': '-2.531600064', 'sx': '0.939999994', 'sy': '1.056469321', 'sz': '0.942241410', 'threshold_x': '2647.873748779', 'threshold_z': '2333.265741882', 'outward_x': '0.572861386', 'outward_z': '-0.819652263', 'shell_width': '15.641599902', 'shell_depth': '9.648552041', 'ground_storey_height': '3.793781333', 'upper_storey_height': '3.285619589', 'storeys': '3', 'door_width': '2.124399987', 'door_height': '2.896838879', 'door_local_x': '0.000000000', 'door_local_z': '4.824276020', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
