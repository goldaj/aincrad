"""E06078 — Maison-atelier de montage de petites lanternes à deux anses décoratives ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06078', 'entrance_id': '106078', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1857.470000000', 'plan_z': '2707.930000000', 'game_x': '976.530029297', 'game_y': '0.729999959', 'game_z': '2489.929931641', 'angle_rad': '-2.448696948', 'sx': '1.192777784', 'sy': '1.035327077', 'sz': '0.867241347', 'threshold_x': '979.366334534', 'threshold_z': '2486.513585510', 'outward_x': '0.638767811', 'outward_z': '-0.769399560', 'shell_width': '19.847822319', 'shell_depth': '8.880551397', 'ground_storey_height': '3.964267377', 'upper_storey_height': '3.219867209', 'storeys': '2', 'door_width': '2.695677791', 'door_height': '2.838866845', 'door_local_x': '0.000000000', 'door_local_z': '4.440275699', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
