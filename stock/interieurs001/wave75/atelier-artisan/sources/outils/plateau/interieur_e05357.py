"""E05357 — Maison-atelier de supports pour lampes à anneau et traverse ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E05357', 'entrance_id': '105357', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+09', 'plan_x': '-1261.530000000', 'plan_z': '2590.820000000', 'game_x': '1572.469970703', 'game_y': '0.879999995', 'game_z': '2372.820068359', 'angle_rad': '0.137706488', 'sx': '0.929444419', 'sy': '1.008037567', 'sz': '0.929310349', 'threshold_x': '1571.816822662', 'threshold_z': '2377.533094788', 'outward_x': '-0.137271677', 'outward_z': '0.990533435', 'shell_width': '15.465955134', 'shell_depth': '9.516137972', 'ground_storey_height': '3.619862904', 'upper_storey_height': '3.134996834', 'storeys': '3', 'door_width': '2.100544387', 'door_height': '2.764039009', 'door_local_x': '0.000000000', 'door_local_z': '4.758068986', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
