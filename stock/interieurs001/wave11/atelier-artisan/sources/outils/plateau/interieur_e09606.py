"""E09606 — Atelier des porte-serviettes de table ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E09606', 'entrance_id': '109606', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+12', 'plan_x': '-654.690000000', 'plan_z': '3294.210000000', 'game_x': '2179.310058594', 'game_y': '0.005160000', 'game_z': '3076.209960938', 'angle_rad': '-2.744006633', 'sx': '0.880555532', 'sy': '1.080040216', 'sz': '1.072413782', 'threshold_x': '2181.436046143', 'threshold_z': '3071.147490540', 'outward_x': '0.387193787', 'outward_z': '-0.921998357', 'shell_width': '14.652444046', 'shell_depth': '10.981517124', 'ground_storey_height': '3.878424417', 'upper_storey_height': '3.358925073', 'storeys': '3', 'door_width': '1.990055502', 'door_height': '2.961470273', 'door_local_x': '0.000000000', 'door_local_z': '5.490758562', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=300
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
