"""E05203 — Maison-atelier de coffrets à devanture à deux arcs et pastille ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E05203', 'entrance_id': '105203', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1998.640000000', 'plan_z': '2566.480000000', 'game_x': '835.359985352', 'game_y': '0.909999967', 'game_z': '2348.479980469', 'angle_rad': '2.981196898', 'sx': '1.408888928', 'sy': '1.075386643', 'sz': '0.865517253', 'threshold_x': '834.652243652', 'threshold_z': '2344.105413513', 'outward_x': '-0.159708895', 'outward_z': '-0.987164155', 'shell_width': '23.443911767', 'shell_depth': '8.862896674', 'ground_storey_height': '3.861713436', 'upper_storey_height': '3.344452461', 'storeys': '3', 'door_width': '3.184088978', 'door_height': '2.948710176', 'door_local_x': '0.000000000', 'door_local_z': '4.431448337', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=73
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
