"""E09269 — Boîtes de petites graines ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E09269', 'entrance_id': '109269', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1884.650000000', 'plan_z': '3246.810000000', 'game_x': '4718.649902344', 'game_y': '0.059999999', 'game_z': '3028.810058594', 'angle_rad': '-2.742261316', 'sx': '0.853888883', 'sy': '1.000352383', 'sz': '1.106034530', 'threshold_x': '4720.851649933', 'threshold_z': '3023.592711792', 'outward_x': '0.388802376', 'outward_z': '-0.921321177', 'shell_width': '14.208711014', 'shell_depth': '11.325793587', 'ground_storey_height': '4.032420455', 'upper_storey_height': '3.111095910', 'storeys': '2', 'door_width': '1.929788876', 'door_height': '2.742966233', 'door_local_x': '0.000000000', 'door_local_z': '5.662896794', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=329
ROLE_INDEX=32
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
