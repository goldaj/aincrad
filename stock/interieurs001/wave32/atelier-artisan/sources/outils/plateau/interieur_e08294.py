"""E08294 — Maison-atelier de montage des petites trousses de carnet à lien ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E08294', 'entrance_id': '108294', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2359.390000000', 'plan_z': '3096.630000000', 'game_x': '474.609985352', 'game_y': '0.250000000', 'game_z': '2878.629882812', 'angle_rad': '0.374547671', 'sx': '0.971111099', 'sy': '1.031711578', 'sz': '1.059482732', 'threshold_x': '472.625404510', 'threshold_z': '2883.678367615', 'outward_x': '-0.365851596', 'outward_z': '0.930673203', 'shell_width': '16.159288686', 'shell_depth': '10.849103173', 'ground_storey_height': '3.855506168', 'upper_storey_height': '3.208623009', 'storeys': '3', 'door_width': '2.194711084', 'door_height': '2.828953148', 'door_local_x': '0.000000000', 'door_local_z': '5.424551586', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
