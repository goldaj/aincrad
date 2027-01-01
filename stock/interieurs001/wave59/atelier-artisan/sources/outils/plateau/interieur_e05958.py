"""E05958 — Maison-atelier de bols hexagonaux à double lèvre ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05958', 'entrance_id': '105958', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '409.100000000', 'plan_z': '2688.480000000', 'game_x': '3243.100097656', 'game_y': '0.759999990', 'game_z': '2470.479980469', 'angle_rad': '-2.423040582', 'sx': '1.262777778', 'sy': '1.058926821', 'sz': '1.156896565', 'threshold_x': '3246.999385681', 'threshold_z': '2466.021151123', 'outward_x': '0.658295420', 'outward_z': '-0.752759683', 'shell_width': '21.012622218', 'shell_depth': '11.846620824', 'ground_storey_height': '3.802606213', 'upper_storey_height': '3.293262413', 'storeys': '3', 'door_width': '2.853877777', 'door_height': '2.903577343', 'door_local_x': '0.000000000', 'door_local_z': '5.923310412', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
