"""E05118 — Maison-atelier de montage des plateaux à encoches ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05118', 'entrance_id': '105118', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+10_+09', 'plan_x': '-141.830000000', 'plan_z': '2553.130000000', 'game_x': '2692.169921875', 'game_y': '0.929480016', 'game_z': '2335.129882812', 'angle_rad': '-2.535963412', 'sx': '1.328888926', 'sy': '1.054768562', 'sz': '0.937931017', 'threshold_x': '2694.903719788', 'threshold_z': '2331.181777039', 'outward_x': '0.569279516', 'outward_z': '-0.822144046', 'shell_width': '22.112711725', 'shell_depth': '9.604413616', 'ground_storey_height': '4.038708825', 'upper_storey_height': '3.280330229', 'storeys': '2', 'door_width': '3.003288972', 'door_height': '2.892175398', 'door_local_x': '0.000000000', 'door_local_z': '4.802206808', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=96
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
