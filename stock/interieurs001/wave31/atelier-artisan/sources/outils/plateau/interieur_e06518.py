"""E06518 — Maison-atelier de tressage des rubans à bandes centrales ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06518', 'entrance_id': '106518', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1949.020000000', 'plan_z': '2780.510000000', 'game_x': '4783.020019531', 'game_y': '0.639999986', 'game_z': '2562.510009766', 'angle_rad': '0.228463584', 'sx': '1.334444494', 'sy': '0.969302893', 'sz': '0.845689667', 'threshold_x': '4782.039371033', 'threshold_z': '2566.727429810', 'outward_x': '-0.226481299', 'outward_z': '0.974015514', 'shell_width': '22.205156387', 'shell_depth': '8.659862194', 'ground_storey_height': '3.907259960', 'upper_storey_height': '3.014531996', 'storeys': '2', 'door_width': '3.015844557', 'door_height': '2.657828532', 'door_local_x': '0.000000000', 'door_local_z': '4.329931097', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
