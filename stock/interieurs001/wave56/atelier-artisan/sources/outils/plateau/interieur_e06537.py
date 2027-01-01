"""E06537 — Maison-atelier de rouleaux à ruban et bout noué ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E06537', 'entrance_id': '106537', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+10', 'plan_x': '-562.460000000', 'plan_z': '2784.080000000', 'game_x': '2271.540039062', 'game_y': '0.635679960', 'game_z': '2566.080078125', 'angle_rad': '0.637045191', 'sx': '1.404444446', 'sy': '1.042497396', 'sz': '1.224137926', 'threshold_x': '2267.811936035', 'threshold_z': '2571.118320313', 'outward_x': '-0.594822798', 'outward_z': '0.803856853', 'shell_width': '23.369955582', 'shell_depth': '12.535172360', 'ground_storey_height': '3.895812771', 'upper_storey_height': '3.242166903', 'storeys': '3', 'door_width': '3.174044448', 'door_height': '2.858527861', 'door_local_x': '0.000000000', 'door_local_z': '6.267586180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
