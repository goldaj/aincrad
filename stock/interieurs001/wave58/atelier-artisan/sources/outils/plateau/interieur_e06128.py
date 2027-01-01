"""E06128 — Maison-atelier de pots à deux épaulements arrondis ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06128', 'entrance_id': '106128', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1633.750000000', 'plan_z': '2715.440000000', 'game_x': '1200.250000000', 'game_y': '0.720239997', 'game_z': '2497.439941406', 'angle_rad': '-2.566332101', 'sx': '0.813888877', 'sy': '1.021739244', 'sz': '1.084482756', 'threshold_x': '1203.270884705', 'threshold_z': '2492.781069641', 'outward_x': '0.544053426', 'outward_z': '-0.839050577', 'shell_width': '13.543110919', 'shell_depth': '11.105103425', 'ground_storey_height': '3.912239567', 'upper_storey_height': '3.177609050', 'storeys': '2', 'door_width': '1.839388863', 'door_height': '2.801609008', 'door_local_x': '0.000000000', 'door_local_z': '5.552551713', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
