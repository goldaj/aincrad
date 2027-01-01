"""E09730 — Atelier des petits mobiles de lune et étoiles ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09730', 'entrance_id': '109730', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+12', 'plan_x': '2450.990000000', 'plan_z': '3311.270000000', 'game_x': '5284.990234375', 'game_y': '-0.010000000', 'game_z': '3093.270019531', 'angle_rad': '0.563392302', 'sx': '0.983333320', 'sy': '0.935872555', 'sz': '1.174137930', 'threshold_x': '5281.779703064', 'threshold_z': '3098.352504883', 'outward_x': '-0.534057281', 'outward_z': '0.845448296', 'shell_width': '16.362666439', 'shell_depth': '12.023172401', 'ground_storey_height': '3.772502268', 'upper_storey_height': '2.910563645', 'storeys': '2', 'door_width': '2.222333302', 'door_height': '2.566162545', 'door_local_x': '0.000000000', 'door_local_z': '6.011586201', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=316
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
