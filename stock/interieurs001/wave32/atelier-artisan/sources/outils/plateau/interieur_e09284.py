"""E09284 — Maison-atelier de montage des petits supports de linge suspendu ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E09284', 'entrance_id': '109284', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1778.480000000', 'plan_z': '3248.620000000', 'game_x': '4612.479980469', 'game_y': '0.059999999', 'game_z': '3030.620117188', 'angle_rad': '0.471587950', 'sx': '1.411111162', 'sy': '1.016089439', 'sz': '0.987931024', 'threshold_x': '4610.182029572', 'threshold_z': '3035.126210632', 'outward_x': '-0.454301480', 'outward_z': '0.890848004', 'shell_width': '23.480889740', 'shell_depth': '10.116413685', 'ground_storey_height': '4.095856530', 'upper_storey_height': '3.160038157', 'storeys': '2', 'door_width': '3.189111227', 'door_height': '2.786117243', 'door_local_x': '0.000000000', 'door_local_z': '5.058206842', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=377
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
