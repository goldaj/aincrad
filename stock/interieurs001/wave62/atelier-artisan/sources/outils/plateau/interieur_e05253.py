"""E05253 — Maison-atelier de coffrets à deux poignées de façade ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05253', 'entrance_id': '105253', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '569.380000000', 'plan_z': '2573.390000000', 'game_x': '3403.379882812', 'game_y': '0.899999976', 'game_z': '2355.389892578', 'angle_rad': '-2.448871508', 'sx': '1.021111118', 'sy': '1.130605936', 'sz': '1.026724127', 'threshold_x': '3406.737069092', 'threshold_z': '2351.344705811', 'outward_x': '0.638633495', 'outward_z': '-0.769511052', 'shell_width': '16.991288997', 'shell_depth': '10.513655063', 'ground_storey_height': '4.060005916', 'upper_storey_height': '3.516184461', 'storeys': '3', 'door_width': '2.307711126', 'door_height': '3.100121477', 'door_local_x': '0.000000000', 'door_local_z': '5.256827532', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=26
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
