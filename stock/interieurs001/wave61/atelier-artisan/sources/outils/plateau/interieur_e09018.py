"""E09018 — Maison-atelier de pochettes à double boucle de fermeture ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09018', 'entrance_id': '109018', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1954.820000000', 'plan_z': '3210.890000000', 'game_x': '4788.819824219', 'game_y': '0.109999999', 'game_z': '2992.889892578', 'angle_rad': '-2.716430415', 'sx': '1.303888853', 'sy': '0.954013526', 'sz': '1.112930986', 'threshold_x': '4791.170155334', 'threshold_z': '2987.698986816', 'outward_x': '0.412468582', 'outward_z': '-0.910971827', 'shell_width': '21.696710519', 'shell_depth': '11.396413292', 'ground_storey_height': '3.425862573', 'upper_storey_height': '2.966982067', 'storeys': '3', 'door_width': '2.946788808', 'door_height': '2.615905089', 'door_local_x': '0.000000000', 'door_local_z': '5.698206646', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=336
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
