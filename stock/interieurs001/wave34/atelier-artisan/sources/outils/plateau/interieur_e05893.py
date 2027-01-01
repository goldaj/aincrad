"""E05893 — Maison-atelier de glaçage de vases à col court évasé ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05893', 'entrance_id': '105893', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+09', 'plan_x': '-1487.860000000', 'plan_z': '2677.740000000', 'game_x': '1346.140014648', 'game_y': '0.769999981', 'game_z': '2459.739990234', 'angle_rad': '-2.737548927', 'sx': '1.054999998', 'sy': '1.029708982', 'sz': '0.893965529', 'threshold_x': '1347.939455566', 'threshold_z': '2455.531440735', 'outward_x': '0.393139667', 'outward_z': '-0.919478767', 'shell_width': '17.555199961', 'shell_depth': '9.154207013', 'ground_storey_height': '4.150756904', 'upper_storey_height': '3.202394933', 'storeys': '2', 'door_width': '2.384299995', 'door_height': '2.823462027', 'door_local_x': '0.000000000', 'door_local_z': '4.577103506', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=139
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
