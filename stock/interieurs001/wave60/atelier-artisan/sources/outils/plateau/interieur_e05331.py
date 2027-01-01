"""E05331 — Maison-atelier de coffrets à couvercle et deux baguettes latérales ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05331', 'entrance_id': '105331', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+09', 'plan_x': '-697.910000000', 'plan_z': '2587.140000000', 'game_x': '2136.090087891', 'game_y': '0.879999995', 'game_z': '2369.139892578', 'angle_rad': '0.452040257', 'sx': '1.325000015', 'sy': '0.996431530', 'sz': '0.881034507', 'threshold_x': '2134.119720154', 'threshold_z': '2373.197704773', 'outward_x': '-0.436801771', 'outward_z': '0.899557788', 'shell_width': '22.048000242', 'shell_depth': '9.021793353', 'ground_storey_height': '3.578185623', 'upper_storey_height': '3.098902057', 'storeys': '3', 'door_width': '2.994500033', 'door_height': '2.732215254', 'door_local_x': '0.000000000', 'door_local_z': '4.510896677', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
