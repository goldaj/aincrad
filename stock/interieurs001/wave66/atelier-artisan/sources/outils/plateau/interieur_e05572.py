"""E05572 — Maison-atelier de coffrets à couvercle nervuré en chevron ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E05572', 'entrance_id': '105572', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '465.880000000', 'plan_z': '2624.480000000', 'game_x': '3299.879882812', 'game_y': '0.834079981', 'game_z': '2406.479980469', 'angle_rad': '0.748571713', 'sx': '1.352777752', 'sy': '0.970758259', 'sz': '1.167241351', 'threshold_x': '3295.812471313', 'threshold_z': '2410.858568726', 'outward_x': '-0.680593003', 'outward_z': '0.732661698', 'shell_width': '22.510221789', 'shell_depth': '11.952551431', 'ground_storey_height': '3.627723615', 'upper_storey_height': '3.019058186', 'storeys': '3', 'door_width': '3.057277719', 'door_height': '2.661819147', 'door_local_x': '0.000000000', 'door_local_z': '5.976275715', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=54
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
