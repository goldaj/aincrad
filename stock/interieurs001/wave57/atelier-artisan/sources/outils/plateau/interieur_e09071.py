"""E09071 — Maison-atelier de broches ovales à trois points ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E09071', 'entrance_id': '109071', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+21_+11', 'plan_x': '2629.670000000', 'plan_z': '3217.890000000', 'game_x': '5463.669921875', 'game_y': '0.099999994', 'game_z': '2999.889892578', 'angle_rad': '0.669682840', 'sx': '1.001666683', 'sy': '1.093767524', 'sz': '1.226724133', 'threshold_x': '5459.771177673', 'threshold_z': '3004.814178162', 'outward_x': '-0.620737359', 'outward_z': '0.784018578', 'shell_width': '16.667733608', 'shell_depth': '12.561655123', 'ground_storey_height': '4.188035848', 'upper_storey_height': '3.401616999', 'storeys': '2', 'door_width': '2.263766704', 'door_height': '2.999110550', 'door_local_x': '0.000000000', 'door_local_z': '6.280827562', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
