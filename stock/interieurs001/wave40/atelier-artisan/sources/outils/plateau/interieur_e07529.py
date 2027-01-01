"""E07529 — Maison-atelier de montage des supports de trois tiges en éventail ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E07529', 'entrance_id': '107529', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-990.420000000', 'plan_z': '2953.550000000', 'game_x': '1843.579956055', 'game_y': '0.427799970', 'game_z': '2735.550048828', 'angle_rad': '2.750987967', 'sx': '0.771666659', 'sy': '0.924405813', 'sz': '1.093103495', 'threshold_x': '1841.449029694', 'threshold_z': '2730.374907227', 'outward_x': '-0.380747626', 'outward_z': '-0.924678996', 'shell_width': '12.840533208', 'shell_depth': '11.193379785', 'ground_storey_height': '3.726279833', 'upper_storey_height': '2.874902079', 'storeys': '2', 'door_width': '1.743966650', 'door_height': '2.534720740', 'door_local_x': '0.000000000', 'door_local_z': '5.596689892', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=225
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
