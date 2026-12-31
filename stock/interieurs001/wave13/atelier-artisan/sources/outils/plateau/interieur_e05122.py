"""E05122 — Atelier des plateaux à poignées courbes ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E05122', 'entrance_id': '105122', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-769.550000000', 'plan_z': '2553.480000000', 'game_x': '2064.449951172', 'game_y': '0.928080022', 'game_z': '2335.479980469', 'angle_rad': '0.396364278', 'sx': '0.905000005', 'sy': '1.031278849', 'sz': '0.971551717', 'threshold_x': '2062.529520569', 'threshold_z': '2340.068667908', 'outward_x': '-0.386067054', 'outward_z': '0.922470720', 'shell_width': '15.059200077', 'shell_depth': '9.948689585', 'ground_storey_height': '4.157085039', 'upper_storey_height': '3.207277219', 'storeys': '2', 'door_width': '2.045300010', 'door_height': '2.827766603', 'door_local_x': '0.000000000', 'door_local_z': '4.974344792', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=78
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
