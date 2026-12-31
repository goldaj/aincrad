"""E07741 — Atelier des coffrets pour lettres pliées ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E07741', 'entrance_id': '107741', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1562.850000000', 'plan_z': '2994.430000000', 'game_x': '1271.150024414', 'game_y': '0.374280006', 'game_z': '2776.429931641', 'angle_rad': '0.401600265', 'sx': '0.853888866', 'sy': '1.018040776', 'sz': '1.147413794', 'threshold_x': '1268.853629608', 'threshold_z': '2781.837274780', 'outward_x': '-0.390891785', 'outward_z': '0.920436642', 'shell_width': '14.208710736', 'shell_depth': '11.749517256', 'ground_storey_height': '3.898078132', 'upper_storey_height': '3.166106814', 'storeys': '2', 'door_width': '1.929788838', 'door_height': '2.791467808', 'door_local_x': '0.000000000', 'door_local_z': '5.874758628', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
