"""E06338 — Maison-atelier de montage des pots de réserve à rebord évasé ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06338', 'entrance_id': '106338', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2267.750000000', 'plan_z': '2749.860000000', 'game_x': '566.250000000', 'game_y': '0.680000007', 'game_z': '2531.860107422', 'angle_rad': '0.383623367', 'sx': '1.133333317', 'sy': '1.107303619', 'sz': '1.021551718', 'threshold_x': '564.292371216', 'threshold_z': '2536.710282288', 'outward_x': '-0.374282920', 'outward_z': '0.927314562', 'shell_width': '18.858666389', 'shell_depth': '10.460689592', 'ground_storey_height': '4.137993626', 'upper_storey_height': '3.443714256', 'storeys': '3', 'door_width': '2.561333296', 'door_height': '3.036226524', 'door_local_x': '0.000000000', 'door_local_z': '5.230344796', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
