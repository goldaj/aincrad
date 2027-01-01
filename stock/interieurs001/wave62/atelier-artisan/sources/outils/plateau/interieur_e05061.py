"""E05061 — Maison-atelier de montage de petites tables à deux pieds obliques ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05061', 'entrance_id': '105061', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2110.520000000', 'plan_z': '2543.810000000', 'game_x': '723.479980469', 'game_y': '0.936760008', 'game_z': '2325.810058594', 'angle_rad': '0.616450292', 'sx': '1.256666706', 'sy': '0.922114968', 'sz': '1.229310397', 'threshold_x': '719.841111755', 'threshold_z': '2330.945615234', 'outward_x': '-0.578142475', 'outward_z': '0.815935830', 'shell_width': '20.910933994', 'shell_depth': '12.588138468', 'ground_storey_height': '3.445943637', 'upper_storey_height': '2.867777551', 'storeys': '3', 'door_width': '2.840066756', 'door_height': '2.528439243', 'door_local_x': '0.000000000', 'door_local_z': '6.294069234', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=17
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
