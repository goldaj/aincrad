"""E06480 — Atelier des petits coussins à nœud de coin ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06480', 'entrance_id': '106480', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-1932.490000000', 'plan_z': '2774.700000000', 'game_x': '901.510009766', 'game_y': '0.649999976', 'game_z': '2556.699951172', 'angle_rad': '-0.177849044', 'sx': '0.757777800', 'sy': '1.130668640', 'sz': '1.074999992', 'threshold_x': '902.483738708', 'threshold_z': '2562.117133789', 'outward_x': '0.176912956', 'outward_z': '0.984226501', 'shell_width': '12.609422588', 'shell_depth': '11.007999920', 'ground_storey_height': '4.060231087', 'upper_storey_height': '3.516379471', 'storeys': '3', 'door_width': '1.712577827', 'door_height': '3.100293411', 'door_local_x': '0.000000000', 'door_local_z': '5.503999960', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
