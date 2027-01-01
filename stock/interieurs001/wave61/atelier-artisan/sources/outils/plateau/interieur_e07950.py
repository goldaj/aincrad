"""E07950 — Maison-atelier de jardinières à deux rangées de pousses ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E07950', 'entrance_id': '107950', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1298.140000000', 'plan_z': '3032.980000000', 'game_x': '4132.140136719', 'game_y': '0.329999983', 'game_z': '2814.979980469', 'angle_rad': '2.966361585', 'sx': '1.055555521', 'sy': '1.052155018', 'sz': '0.898275877', 'threshold_x': '4131.338336945', 'threshold_z': '2810.451238403', 'outward_x': '-0.174335672', 'outward_z': '-0.984686282', 'shell_width': '17.564443864', 'shell_depth': '9.198344976', 'ground_storey_height': '3.778288669', 'upper_storey_height': '3.272202106', 'storeys': '3', 'door_width': '2.385555477', 'door_height': '2.885009059', 'door_local_x': '0.000000000', 'door_local_z': '4.599172488', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=258
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
