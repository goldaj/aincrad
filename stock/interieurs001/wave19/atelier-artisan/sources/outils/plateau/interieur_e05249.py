"""E05249 — Atelier des fabricants de casiers à petites portes ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E05249', 'entrance_id': '105249', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '736.530000000', 'plan_z': '2573.050000000', 'game_x': '3570.530029297', 'game_y': '0.899999976', 'game_z': '2355.050048828', 'angle_rad': '2.604554846', 'sx': '0.842222231', 'sy': '1.071082354', 'sz': '0.893965520', 'threshold_x': '3568.188415070', 'threshold_z': '2351.117273865', 'outward_x': '-0.511593042', 'outward_z': '-0.859227886', 'shell_width': '14.014577923', 'shell_depth': '9.154206924', 'ground_storey_height': '4.101174332', 'upper_storey_height': '3.331066120', 'storeys': '2', 'door_width': '1.903422242', 'door_height': '2.936907814', 'door_local_x': '0.000000000', 'door_local_z': '4.577103462', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=11
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
