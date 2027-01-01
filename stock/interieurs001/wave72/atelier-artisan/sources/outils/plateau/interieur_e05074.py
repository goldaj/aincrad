"""E05074 — Maison-atelier de coffrets à devanture à deux losanges ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E05074', 'entrance_id': '105074', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+09', 'plan_x': '478.590000000', 'plan_z': '2546.180000000', 'game_x': '3312.590087891', 'game_y': '0.930000007', 'game_z': '2328.179931641', 'angle_rad': '0.745081068', 'sx': '1.212222245', 'sy': '1.063457489', 'sz': '1.227586215', 'threshold_x': '3308.328497009', 'threshold_z': '2332.799791260', 'outward_x': '-0.678031400', 'outward_z': '0.735032938', 'shell_width': '20.171378152', 'shell_depth': '12.570482845', 'ground_storey_height': '3.818875843', 'upper_storey_height': '3.307352791', 'storeys': '3', 'door_width': '2.739622273', 'door_height': '2.916000435', 'door_local_x': '0.000000000', 'door_local_z': '6.285241423', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
