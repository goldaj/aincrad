"""E05257 — Maison-atelier de poignées tournées à deux collerettes décalées ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E05257', 'entrance_id': '105257', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1707.880000000', 'plan_z': '2574.830000000', 'game_x': '4541.879882812', 'game_y': '0.899999976', 'game_z': '2356.830078125', 'angle_rad': '-2.908067598', 'sx': '0.797222199', 'sy': '1.133721948', 'sz': '0.925862084', 'threshold_x': '4542.976854019', 'threshold_z': '2352.218334656', 'outward_x': '0.231408328', 'outward_z': '-0.972856714', 'shell_width': '13.265777398', 'shell_depth': '9.480827739', 'ground_storey_height': '4.071195514', 'upper_storey_height': '3.525875257', 'storeys': '3', 'door_width': '1.801722171', 'door_height': '3.108665581', 'door_local_x': '0.000000000', 'door_local_z': '4.740413870', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
