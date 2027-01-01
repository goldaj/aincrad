"""E07503 — Maison-atelier de paquets à corde latérale et trois petits cachets ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E07503', 'entrance_id': '107503', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1563.480000000', 'plan_z': '2949.400000000', 'game_x': '1270.520019531', 'game_y': '0.429999977', 'game_z': '2731.399902344', 'angle_rad': '0.340688267', 'sx': '0.902222251', 'sy': '1.091606259', 'sz': '1.152586256', 'threshold_x': '1268.548202972', 'threshold_z': '2736.961969604', 'outward_x': '-0.334135880', 'outward_z': '0.942524914', 'shell_width': '15.012978264', 'shell_depth': '11.802483256', 'ground_storey_height': '3.919958077', 'upper_storey_height': '3.394895467', 'storeys': '3', 'door_width': '2.039022288', 'door_height': '2.993184363', 'door_local_x': '0.000000000', 'door_local_z': '5.901241628', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
