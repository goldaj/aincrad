"""E09475 — Maison-atelier de plateaux de collation à coupe et deux petits pains ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E09475', 'entrance_id': '109475', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-808.750000000', 'plan_z': '3274.650000000', 'game_x': '2025.250000000', 'game_y': '0.029999999', 'game_z': '3056.649902344', 'angle_rad': '-2.823593647', 'sx': '0.785555530', 'sy': '1.070450306', 'sz': '1.264655178', 'threshold_x': '2027.274526367', 'threshold_z': '3050.499506836', 'outward_x': '0.312666519', 'outward_z': '-0.949862963', 'shell_width': '13.071644025', 'shell_depth': '12.950069021', 'ground_storey_height': '3.843987049', 'upper_storey_height': '3.329100451', 'storeys': '3', 'door_width': '1.775355499', 'door_height': '2.935174739', 'door_local_x': '0.000000000', 'door_local_z': '6.475034511', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=374
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
