"""E07934 — Maison-atelier de pots à fleur à deux tiges en éventail ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E07934', 'entrance_id': '107934', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1214.140000000', 'plan_z': '3030.240000000', 'game_x': '1619.859985352', 'game_y': '0.329999983', 'game_z': '2812.239990234', 'angle_rad': '3.055547920', 'sx': '1.294444447', 'sy': '1.112994313', 'sz': '0.825000014', 'threshold_x': '1619.496980705', 'threshold_z': '2808.031617126', 'outward_x': '-0.085938598', 'outward_z': '-0.996300435', 'shell_width': '21.539555602', 'shell_depth': '8.448000139', 'ground_storey_height': '3.996762579', 'upper_storey_height': '3.461412314', 'storeys': '3', 'door_width': '2.925444451', 'door_height': '3.051830407', 'door_local_x': '0.000000000', 'door_local_z': '4.224000070', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
