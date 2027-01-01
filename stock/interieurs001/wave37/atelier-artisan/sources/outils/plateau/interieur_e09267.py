"""E09267 — Maison-atelier de montage des petites housses à couture latérale ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09267', 'entrance_id': '109267', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2330.940000000', 'plan_z': '3246.700000000', 'game_x': '503.059997559', 'game_y': '0.059999999', 'game_z': '3028.699951172', 'angle_rad': '-2.750813428', 'sx': '0.700000009', 'sy': '1.075635672', 'sz': '1.189655192', 'threshold_x': '505.380127411', 'threshold_z': '3023.068104248', 'outward_x': '0.380909012', 'outward_z': '-0.924612527', 'shell_width': '11.648000157', 'shell_depth': '12.182069168', 'ground_storey_height': '4.118608987', 'upper_storey_height': '3.345226939', 'storeys': '2', 'door_width': '1.582000021', 'door_height': '2.949393012', 'door_local_x': '0.000000000', 'door_local_z': '6.091034584', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=283
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
