"""E05739 — Maison-atelier de tasses à anse en demi-cœur ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05739', 'entrance_id': '105739', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2215.140000000', 'plan_z': '2652.330000000', 'game_x': '618.859985352', 'game_y': '0.802679956', 'game_z': '2434.330078125', 'angle_rad': '0.360759545', 'sx': '1.210000000', 'sy': '1.041270137', 'sz': '1.015517272', 'threshold_x': '617.024658051', 'threshold_z': '2439.194832764', 'outward_x': '-0.352984987', 'outward_z': '0.935628986', 'shell_width': '20.134399997', 'shell_depth': '10.398896864', 'ground_storey_height': '3.987023354', 'upper_storey_height': '3.238350126', 'storeys': '2', 'door_width': '2.734600000', 'door_height': '2.855162715', 'door_local_x': '0.000000000', 'door_local_z': '5.199448432', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=93
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
