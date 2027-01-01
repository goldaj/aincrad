"""E07666 — Maison-atelier de montage des petits supports de notes sur pupitre incliné ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07666', 'entrance_id': '107666', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+10', 'plan_x': '-444.650000000', 'plan_z': '2978.640000000', 'game_x': '2389.350097656', 'game_y': '0.399999976', 'game_z': '2760.639892578', 'angle_rad': '0.398458690', 'sx': '0.903888876', 'sy': '0.968687713', 'sz': '0.906896531', 'threshold_x': '2387.548501434', 'threshold_z': '2764.919446411', 'outward_x': '-0.387998239', 'outward_z': '0.921660114', 'shell_width': '15.040710898', 'shell_depth': '9.286620474', 'ground_storey_height': '3.709105254', 'upper_storey_height': '3.012618788', 'storeys': '2', 'door_width': '2.042788860', 'door_height': '2.656141709', 'door_local_x': '0.000000000', 'door_local_z': '4.643310237', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=157
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
