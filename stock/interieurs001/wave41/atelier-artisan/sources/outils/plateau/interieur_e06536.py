"""E06536 — Maison-atelier de tressage des rubans à boucle fermée ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E06536', 'entrance_id': '106536', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+10', 'plan_x': '-1454.040000000', 'plan_z': '2783.790000000', 'game_x': '1379.959960938', 'game_y': '0.636839986', 'game_z': '2565.790039062', 'angle_rad': '0.362155798', 'sx': '0.947222235', 'sy': '0.976549327', 'sz': '0.932758639', 'threshold_x': '1378.267964630', 'threshold_z': '2570.255986938', 'outward_x': '-0.354291017', 'outward_z': '0.935135217', 'shell_width': '15.761777994', 'shell_depth': '9.551448463', 'ground_storey_height': '3.936470339', 'upper_storey_height': '3.037068408', 'storeys': '2', 'door_width': '2.140722252', 'door_height': '2.677698256', 'door_local_x': '0.000000000', 'door_local_z': '4.775724231', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=158
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
