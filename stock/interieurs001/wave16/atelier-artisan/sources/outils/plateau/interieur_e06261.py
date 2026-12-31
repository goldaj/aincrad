"""E06261 — Atelier des émaux à motifs de feuilles ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E06261', 'entrance_id': '106261', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1471.280000000', 'plan_z': '2737.810000000', 'game_x': '1362.719970703', 'game_y': '0.690760016', 'game_z': '2519.810058594', 'angle_rad': '0.314333788', 'sx': '1.223888884', 'sy': '1.082005143', 'sz': '1.201724163', 'threshold_x': '1360.817621155', 'threshold_z': '2525.661413574', 'outward_x': '-0.309182971', 'outward_z': '0.951002571', 'shell_width': '20.365511025', 'shell_depth': '12.305655433', 'ground_storey_height': '4.043453220', 'upper_storey_height': '3.365035995', 'storeys': '3', 'door_width': '2.765988877', 'door_height': '2.966858103', 'door_local_x': '0.000000000', 'door_local_z': '6.152827717', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
