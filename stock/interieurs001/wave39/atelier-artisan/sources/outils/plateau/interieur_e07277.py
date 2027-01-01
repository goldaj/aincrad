"""E07277 — Maison-atelier de montage des supports de trois petites cartes à échelle ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E07277', 'entrance_id': '107277', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1172.730000000', 'plan_z': '2911.990000000', 'game_x': '4006.729980469', 'game_y': '0.479999989', 'game_z': '2693.989990234', 'angle_rad': '-0.163188281', 'sx': '1.267777777', 'sy': '1.122078776', 'sz': '1.114655201', 'threshold_x': '4007.657173538', 'threshold_z': '2699.621203003', 'outward_x': '0.162464950', 'outward_z': '0.986714315', 'shell_width': '21.095822216', 'shell_depth': '11.414069254', 'ground_storey_height': '4.193208387', 'upper_storey_height': '3.489664994', 'storeys': '3', 'door_width': '2.865177777', 'door_height': '3.076740005', 'door_local_x': '0.000000000', 'door_local_z': '5.707034627', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
