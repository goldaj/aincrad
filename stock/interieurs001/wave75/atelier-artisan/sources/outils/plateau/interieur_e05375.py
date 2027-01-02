"""E05375 — Maison-atelier de plaques en relief à branches et quatre feuilles ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E05375', 'entrance_id': '105375', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '620.650000000', 'plan_z': '2592.960000000', 'game_x': '3454.649902344', 'game_y': '0.879999995', 'game_z': '2374.959960938', 'angle_rad': '0.731467493', 'sx': '1.412222179', 'sy': '1.103371859', 'sz': '1.215517250', 'threshold_x': '3450.492872620', 'threshold_z': '2379.591419983', 'outward_x': '-0.667962455', 'outward_z': '0.744194974', 'shell_width': '23.499377051', 'shell_depth': '12.446896644', 'ground_storey_height': '3.962208344', 'upper_storey_height': '3.431486480', 'storeys': '3', 'door_width': '3.191622124', 'door_height': '3.025445636', 'door_local_x': '0.000000000', 'door_local_z': '6.223448322', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
