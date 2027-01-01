"""E06378 — Maison-atelier de finition des coussins à nœud de coin ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E06378', 'entrance_id': '106378', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+09', 'plan_x': '1874.010000000', 'plan_z': '2757.940000000', 'game_x': '4708.009765625', 'game_y': '0.669999957', 'game_z': '2539.939941406', 'angle_rad': '-2.843315885', 'sx': '1.095000047', 'sy': '1.044935703', 'sz': '1.099137889', 'threshold_x': '4709.663564148', 'threshold_z': '2534.560845337', 'outward_x': '0.293873503', 'outward_z': '-0.955844320', 'shell_width': '18.220800780', 'shell_depth': '11.255171980', 'ground_storey_height': '3.752364110', 'upper_storey_height': '3.249750037', 'storeys': '3', 'door_width': '2.474700106', 'door_height': '2.865213698', 'door_local_x': '0.000000000', 'door_local_z': '5.627585990', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=172
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
