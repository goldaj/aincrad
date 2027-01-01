"""E07273 — Maison-atelier de montage des petits supports de vases à entretoise basse ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E07273', 'entrance_id': '107273', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+10', 'plan_x': '1460.680000000', 'plan_z': '2911.620000000', 'game_x': '4294.680175781', 'game_y': '0.479999989', 'game_z': '2693.620117188', 'angle_rad': '-0.346796924', 'sx': '1.281666690', 'sy': '1.089920402', 'sz': '1.018103426', 'threshold_x': '4296.451902161', 'threshold_z': '2698.522475586', 'outward_x': '0.339887172', 'outward_z': '0.940466220', 'shell_width': '21.326933727', 'shell_depth': '10.425379078', 'ground_storey_height': '4.173305218', 'upper_storey_height': '3.389652449', 'storeys': '2', 'door_width': '2.896566720', 'door_height': '2.988561741', 'door_local_x': '0.000000000', 'door_local_z': '5.212689539', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
