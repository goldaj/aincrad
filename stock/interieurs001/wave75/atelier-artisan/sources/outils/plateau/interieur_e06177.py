"""E06177 — Maison-atelier de chandeliers à trois coupelles sur arc oblong ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06177', 'entrance_id': '106177', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-601.530000000', 'plan_z': '2724.920000000', 'game_x': '2232.469970703', 'game_y': '0.712319970', 'game_z': '2506.919921875', 'angle_rad': '0.385194173', 'sx': '1.170555556', 'sy': '1.048999906', 'sz': '1.235344855', 'threshold_x': '2230.093433990', 'threshold_z': '2512.781428833', 'outward_x': '-0.375739089', 'outward_z': '0.926725492', 'shell_width': '19.478044454', 'shell_depth': '12.649931314', 'ground_storey_height': '3.766958661', 'upper_storey_height': '3.262389706', 'storeys': '3', 'door_width': '2.645455557', 'door_height': '2.876357741', 'door_local_x': '0.000000000', 'door_local_z': '6.324965657', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
