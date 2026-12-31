"""E09687 — Atelier des petits bancs capitonnés ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E09687', 'entrance_id': '109687', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+12', 'plan_x': '-2282.470000000', 'plan_z': '3305.780000000', 'game_x': '551.530029297', 'game_y': '-0.010000000', 'game_z': '3087.780029297', 'angle_rad': '-2.748893574', 'sx': '0.811111123', 'sy': '1.100472689', 'sz': '0.974137918', 'threshold_x': '553.438695831', 'threshold_z': '3083.172100525', 'outward_x': '0.382683431', 'outward_z': '-0.923879533', 'shell_width': '13.496889086', 'shell_depth': '9.975172281', 'ground_storey_height': '4.112466438', 'upper_storey_height': '3.422470062', 'storeys': '3', 'door_width': '1.833111138', 'door_height': '3.017496112', 'door_local_x': '0.000000000', 'door_local_z': '4.987586140', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=403
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
