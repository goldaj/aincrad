"""E05018 — Maison-atelier des artisans de petites équerres de rangement ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05018', 'entrance_id': '105018', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+09', 'plan_x': '950.240000000', 'plan_z': '2537.450000000', 'game_x': '3784.239990234', 'game_y': '0.939999998', 'game_z': '2319.449951172', 'angle_rad': '-0.521504415', 'sx': '0.693333313', 'sy': '1.138594031', 'sz': '0.937931030', 'threshold_x': '3786.632378235', 'threshold_z': '2323.613804016', 'outward_x': '0.498185135', 'outward_z': '0.867070684', 'shell_width': '11.537066331', 'shell_depth': '9.604413746', 'ground_storey_height': '4.088691167', 'upper_storey_height': '3.541027437', 'storeys': '3', 'door_width': '1.566933288', 'door_height': '3.122024834', 'door_local_x': '0.000000000', 'door_local_z': '4.802206873', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
