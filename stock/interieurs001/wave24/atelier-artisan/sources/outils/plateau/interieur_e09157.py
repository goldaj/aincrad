"""E09157 — Maison-atelier de décoration de médaillons à pétales latéraux ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E09157', 'entrance_id': '109157', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-2030.460000000', 'plan_z': '3230.710000000', 'game_x': '803.539978027', 'game_y': '0.089159995', 'game_z': '3012.709960938', 'angle_rad': '-0.514348545', 'sx': '1.003333311', 'sy': '1.082613230', 'sz': '1.213793131', 'threshold_x': '806.597371216', 'threshold_z': '3018.120493164', 'outward_x': '0.491967788', 'outward_z': '0.870613402', 'shell_width': '16.695466298', 'shell_depth': '12.429241664', 'ground_storey_height': '4.145326057', 'upper_storey_height': '3.366927145', 'storeys': '2', 'door_width': '2.267533283', 'door_height': '2.968525476', 'door_local_x': '0.000000000', 'door_local_z': '6.214620832', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
