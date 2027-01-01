"""E09546 — Maison-atelier de porte-linges à tablette et barre en V ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E09546', 'entrance_id': '109546', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2084.920000000', 'plan_z': '3284.100000000', 'game_x': '749.080017090', 'game_y': '0.015600000', 'game_z': '3066.100097656', 'angle_rad': '-0.451865728', 'sx': '1.178333319', 'sy': '1.110791683', 'sz': '0.902586198', 'threshold_x': '751.097857971', 'threshold_z': '3070.257523499', 'outward_x': '0.436644765', 'outward_z': '0.899634008', 'shell_width': '19.607466421', 'shell_depth': '9.242482666', 'ground_storey_height': '3.988852934', 'upper_storey_height': '3.454562135', 'storeys': '3', 'door_width': '2.663033300', 'door_height': '3.045790795', 'door_local_x': '0.000000000', 'door_local_z': '4.621241333', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=337
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
