"""E06171 — Maison-atelier de cadres à tissage à deux bandes en V ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E06171', 'entrance_id': '106171', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2227.390000000', 'plan_z': '2723.350000000', 'game_x': '606.609985352', 'game_y': '0.718599975', 'game_z': '2505.350097656', 'angle_rad': '-2.812074480', 'sx': '1.199444442', 'sy': '0.978407800', 'sz': '1.213793047', 'threshold_x': '608.620956726', 'threshold_z': '2499.469833984', 'outward_x': '0.323587162', 'outward_z': '-0.946198366', 'shell_width': '19.958755518', 'shell_depth': '12.429240801', 'ground_storey_height': '3.513462411', 'upper_storey_height': '3.042848259', 'storeys': '3', 'door_width': '2.710744439', 'door_height': '2.682794188', 'door_local_x': '0.000000000', 'door_local_z': '6.214620400', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=170
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
