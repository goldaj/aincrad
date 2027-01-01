"""E05221 — Maison-atelier de montage de petites boîtes à volet latéral ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05221', 'entrance_id': '105221', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2155.200000000', 'plan_z': '2569.130000000', 'game_x': '678.799987793', 'game_y': '0.909999967', 'game_z': '2351.129882812', 'angle_rad': '0.598997002', 'sx': '0.989444430', 'sy': '0.958756864', 'sz': '1.202586174', 'threshold_x': '675.328446655', 'threshold_z': '2356.215157776', 'outward_x': '-0.563814379', 'outward_z': '0.825901535', 'shell_width': '16.464355311', 'shell_depth': '12.314482421', 'ground_storey_height': '3.671080033', 'upper_storey_height': '2.981733847', 'storeys': '2', 'door_width': '2.236144411', 'door_height': '2.628911321', 'door_local_x': '0.000000000', 'door_local_z': '6.157241210', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
