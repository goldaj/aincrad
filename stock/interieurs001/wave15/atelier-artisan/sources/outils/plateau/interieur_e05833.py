"""E05833 — Atelier des petits bols à bord riveté ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E05833', 'entrance_id': '105833', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-779.020000000', 'plan_z': '2668.310000000', 'game_x': '2054.979980469', 'game_y': '0.779999971', 'game_z': '2450.310058594', 'angle_rad': '0.395840694', 'sx': '1.091666621', 'sy': '1.001782656', 'sz': '1.150000014', 'threshold_x': '2052.709661865', 'threshold_z': '2455.742755737', 'outward_x': '-0.385584010', 'outward_z': '0.922672732', 'shell_width': '18.165332576', 'shell_depth': '11.776000138', 'ground_storey_height': '4.038185885', 'upper_storey_height': '3.115544059', 'storeys': '2', 'door_width': '2.467166564', 'door_height': '2.746888042', 'door_local_x': '0.000000000', 'door_local_z': '5.888000069', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
