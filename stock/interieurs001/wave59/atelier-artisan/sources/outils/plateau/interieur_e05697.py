"""E05697 — Maison-atelier de bougeoirs à base annulaire et bouton ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05697', 'entrance_id': '105697', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-600.900000000', 'plan_z': '2646.230000000', 'game_x': '2233.100097656', 'game_y': '0.810000002', 'game_z': '2428.229980469', 'angle_rad': '0.594633676', 'sx': '0.953888864', 'sy': '1.062251925', 'sz': '0.926724127', 'threshold_x': '2230.442019958', 'threshold_z': '2432.160376282', 'outward_x': '-0.560205346', 'outward_z': '0.828353771', 'shell_width': '15.872710689', 'shell_depth': '9.489655061', 'ground_storey_height': '3.969635445', 'upper_storey_height': '3.303603488', 'storeys': '3', 'door_width': '2.155788832', 'door_height': '2.912694780', 'door_local_x': '0.000000000', 'door_local_z': '4.744827530', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
