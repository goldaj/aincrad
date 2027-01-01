"""E05701 — Maison-atelier de montage des porte-étiquettes de casier ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E05701', 'entrance_id': '105701', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '568.010000000', 'plan_z': '2646.860000000', 'game_x': '3402.010009766', 'game_y': '0.810000002', 'game_z': '2428.860107422', 'angle_rad': '-2.464928485', 'sx': '1.090000003', 'sy': '0.965833127', 'sz': '1.125862044', 'threshold_x': '3405.619660645', 'threshold_z': '2424.365790405', 'outward_x': '0.626195679', 'outward_z': '-0.779665936', 'shell_width': '18.137600045', 'shell_depth': '11.528827332', 'ground_storey_height': '3.893273337', 'upper_storey_height': '3.003741027', 'storeys': '2', 'door_width': '2.463400006', 'door_height': '2.648314436', 'door_local_x': '0.000000000', 'door_local_z': '5.764413666', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
