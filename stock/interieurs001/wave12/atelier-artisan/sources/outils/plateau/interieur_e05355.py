"""E05355 — Atelier des supports de verrerie ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E05355', 'entrance_id': '105355', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+09', 'plan_x': '2274.940000000', 'plan_z': '2590.510000000', 'game_x': '5108.939941406', 'game_y': '0.879999995', 'game_z': '2372.510009766', 'angle_rad': '-2.933549409', 'sx': '1.209999995', 'sy': '1.012128830', 'sz': '1.245689669', 'threshold_x': '5110.257275848', 'threshold_z': '2366.269606323', 'outward_x': '0.206545735', 'outward_z': '-0.978436947', 'shell_width': '20.134399915', 'shell_depth': '12.755862206', 'ground_storey_height': '4.079891314', 'upper_storey_height': '3.147720661', 'storeys': '2', 'door_width': '2.734599989', 'door_height': '2.775257252', 'door_local_x': '0.000000000', 'door_local_z': '6.377931103', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=42
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
