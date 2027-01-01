"""E09690 — Maison-atelier de sculpture de petites souris sur socle de bois ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09690', 'entrance_id': '109690', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+12', 'plan_x': '-726.810000000', 'plan_z': '3305.970000000', 'game_x': '2107.189941406', 'game_y': '-0.010000000', 'game_z': '3087.969970703', 'angle_rad': '0.408057969', 'sx': '1.041111109', 'sy': '1.055027246', 'sz': '1.221551672', 'threshold_x': '2104.708045349', 'threshold_z': '3093.710791016', 'outward_x': '-0.396827500', 'outward_z': '0.917893205', 'shell_width': '17.324088856', 'shell_depth': '12.508689124', 'ground_storey_height': '4.039699327', 'upper_storey_height': '3.281134737', 'storeys': '2', 'door_width': '2.352911107', 'door_height': '2.892884710', 'door_local_x': '0.000000000', 'door_local_z': '6.254344562', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
