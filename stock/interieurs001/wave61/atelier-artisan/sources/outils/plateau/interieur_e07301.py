"""E07301 — Maison-atelier de cahiers à double dos et onglet central ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E07301', 'entrance_id': '107301', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2225.830000000', 'plan_z': '2915.720000000', 'game_x': '608.169982910', 'game_y': '0.469999999', 'game_z': '2697.719970703', 'angle_rad': '-3.118728841', 'sx': '1.253333321', 'sy': '0.950338781', 'sz': '0.952586179', 'threshold_x': '608.281485529', 'threshold_z': '2692.844004211', 'outward_x': '0.022861821', 'outward_z': '-0.999738634', 'shell_width': '20.855466465', 'shell_depth': '9.754482470', 'ground_storey_height': '3.551416024', 'upper_storey_height': '2.955553609', 'storeys': '3', 'door_width': '2.832533306', 'door_height': '2.605828937', 'door_local_x': '0.000000000', 'door_local_z': '4.877241235', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=158
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
