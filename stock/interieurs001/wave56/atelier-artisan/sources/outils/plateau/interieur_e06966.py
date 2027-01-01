"""E06966 — Maison-atelier de paquets à corde latérale et cachet ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E06966', 'entrance_id': '106966', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1109.550000000', 'plan_z': '2856.110000000', 'game_x': '1724.449951172', 'game_y': '0.550000012', 'game_z': '2638.110107422', 'angle_rad': '-0.408756093', 'sx': '0.975555574', 'sy': '1.073228717', 'sz': '1.085344831', 'threshold_x': '1726.658668365', 'threshold_z': '2643.209267578', 'outward_x': '0.397468206', 'outward_z': '0.917615946', 'shell_width': '16.233244755', 'shell_depth': '11.113931067', 'ground_storey_height': '4.109392757', 'upper_storey_height': '3.337741309', 'storeys': '2', 'door_width': '2.204755598', 'door_height': '2.942793142', 'door_local_x': '0.000000000', 'door_local_z': '5.556965533', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=222
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
