"""E06604 — Maison-atelier de cadres à tissage à deux bandes asymétriques ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E06604', 'entrance_id': '106604', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1632.550000000', 'plan_z': '2795.060000000', 'game_x': '1201.449951172', 'game_y': '0.621760011', 'game_z': '2577.060058594', 'angle_rad': '-2.819579422', 'sx': '0.938888887', 'sy': '1.007733345', 'sz': '1.156896520', 'threshold_x': '1203.324542542', 'threshold_z': '2571.441205444', 'outward_x': '0.316476953', 'outward_z': '-0.948600199', 'shell_width': '15.623111083', 'shell_depth': '11.846620365', 'ground_storey_height': '3.618770442', 'upper_storey_height': '3.134050703', 'storeys': '3', 'door_width': '2.121888885', 'door_height': '2.763204832', 'door_local_x': '0.000000000', 'door_local_z': '5.923310182', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
