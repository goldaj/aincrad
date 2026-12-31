"""E05905 — Atelier des petites attaches de lanternes ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E05905', 'entrance_id': '105905', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '692.740000000', 'plan_z': '2679.880000000', 'game_x': '3526.739990234', 'game_y': '0.769999981', 'game_z': '2461.879882812', 'angle_rad': '0.671777212', 'sx': '1.078333313', 'sy': '0.990408003', 'sz': '1.243103454', 'threshold_x': '3522.778747253', 'threshold_z': '2466.861632385', 'outward_x': '-0.622378023', 'outward_z': '0.782716805', 'shell_width': '17.943466328', 'shell_depth': '12.729379366', 'ground_storey_height': '3.556555140', 'upper_storey_height': '3.080168890', 'storeys': '3', 'door_width': '2.437033287', 'door_height': '2.715698745', 'door_local_x': '0.000000000', 'door_local_z': '6.364689683', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
