"""E09351 — Maison-atelier de boîtes à deux pelotes et tringle de rangement ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E09351', 'entrance_id': '109351', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+11', 'plan_x': '-1159.480000000', 'plan_z': '3258.820000000', 'game_x': '1674.520019531', 'game_y': '0.049999997', 'game_z': '3040.820068359', 'angle_rad': '-2.646617297', 'sx': '0.825555572', 'sy': '1.128914833', 'sz': '0.826724132', 'threshold_x': '1676.530654907', 'threshold_z': '3037.095263062', 'outward_x': '0.475009966', 'outward_z': '-0.879980416', 'shell_width': '13.737244713', 'shell_depth': '8.465655113', 'ground_storey_height': '4.053933166', 'upper_storey_height': '3.510925131', 'storeys': '3', 'door_width': '1.865755592', 'door_height': '3.095484472', 'door_local_x': '0.000000000', 'door_local_z': '4.232827556', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
