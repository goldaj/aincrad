"""E05520 — Vases pour boutures d’eau ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05520', 'entrance_id': '105520', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+09', 'plan_x': '2104.290000000', 'plan_z': '2616.550000000', 'game_x': '4938.290039062', 'game_y': '0.845799983', 'game_z': '2398.550048828', 'angle_rad': '0.282917879', 'sx': '1.189999970', 'sy': '1.075832725', 'sz': '1.224137888', 'threshold_x': '4936.540387878', 'threshold_z': '2404.568466797', 'outward_x': '-0.279158711', 'outward_z': '0.960244976', 'shell_width': '19.801599508', 'shell_depth': '12.535171975', 'ground_storey_height': '4.119363502', 'upper_storey_height': '3.345839773', 'storeys': '2', 'door_width': '2.689399933', 'door_height': '2.949933331', 'door_local_x': '0.000000000', 'door_local_z': '6.267585988', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
