"""E07276 — Maison-atelier de cahiers à deux signets verticaux ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E07276', 'entrance_id': '107276', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1649.410000000', 'plan_z': '2911.870000000', 'game_x': '1184.589965820', 'game_y': '0.479999989', 'game_z': '2693.870117188', 'angle_rad': '0.611912432', 'sx': '1.386111087', 'sy': '0.985509098', 'sz': '1.025862056', 'threshold_x': '1181.572801208', 'threshold_z': '2698.169485474', 'outward_x': '-0.574433933', 'outward_z': '0.818550949', 'shell_width': '23.064888496', 'shell_depth': '10.504827453', 'ground_storey_height': '3.773514335', 'upper_storey_height': '3.064933293', 'storeys': '2', 'door_width': '3.132611058', 'door_height': '2.702265946', 'door_local_x': '0.000000000', 'door_local_z': '5.252413727', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
