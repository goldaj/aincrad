"""E07254 — Cadres de broderie à exposer ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07254', 'entrance_id': '107254', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '763.990000000', 'plan_z': '2908.590000000', 'game_x': '3597.989990234', 'game_y': '0.479999989', 'game_z': '2690.590087891', 'angle_rad': '2.975088246', 'sx': '1.404444485', 'sy': '1.025215507', 'sz': '1.132758625', 'threshold_x': '3597.028766479', 'threshold_z': '2684.870573120', 'outward_x': '-0.165736120', 'outward_z': '-0.986170137', 'shell_width': '23.369956229', 'shell_depth': '11.599448317', 'ground_storey_height': '3.925550175', 'upper_storey_height': '3.188420225', 'storeys': '2', 'door_width': '3.174044536', 'door_height': '2.811140919', 'door_local_x': '0.000000000', 'door_local_z': '5.799724159', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
