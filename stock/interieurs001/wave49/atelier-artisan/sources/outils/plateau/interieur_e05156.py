"""E05156 — Maison-atelier de fabrication des petites boîtes à pièces de jeu à rainures ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05156', 'entrance_id': '105156', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+09', 'plan_x': '382.510000000', 'plan_z': '2558.610000000', 'game_x': '3216.510009766', 'game_y': '0.919999957', 'game_z': '2340.610107422', 'angle_rad': '-2.466499273', 'sx': '0.693888876', 'sy': '1.027150631', 'sz': '1.170689659', 'threshold_x': '3220.256037903', 'threshold_z': '2335.930953369', 'outward_x': '0.624970217', 'outward_z': '-0.780648594', 'shell_width': '11.546310898', 'shell_depth': '11.987862104', 'ground_storey_height': '3.932959766', 'upper_storey_height': '3.194438462', 'storeys': '2', 'door_width': '1.568188860', 'door_height': '2.816447030', 'door_local_x': '0.000000000', 'door_local_z': '5.993931052', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=26
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
