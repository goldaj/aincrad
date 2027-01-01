"""E09125 — Maison-atelier de montage des petits cadres à pendentifs obliques ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E09125', 'entrance_id': '109125', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2328.980000000', 'plan_z': '3225.980000000', 'game_x': '5162.979980469', 'game_y': '0.089999996', 'game_z': '3007.979980469', 'angle_rad': '-0.410152363', 'sx': '1.297222259', 'sy': '0.953668654', 'sz': '0.943103456', 'threshold_x': '5164.905415955', 'threshold_z': '3012.408179016', 'outward_x': '0.398749059', 'outward_z': '0.917060079', 'shell_width': '21.585778383', 'shell_depth': '9.657379393', 'ground_storey_height': '3.844238344', 'upper_storey_height': '2.965909514', 'storeys': '2', 'door_width': '2.931722304', 'door_height': '2.614959449', 'door_local_x': '0.000000000', 'door_local_z': '4.828689696', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=293
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
