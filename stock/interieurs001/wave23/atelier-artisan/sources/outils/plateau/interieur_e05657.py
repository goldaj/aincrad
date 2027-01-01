"""E05657 — Maison-atelier de décoration des petites cruches à bande ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05657', 'entrance_id': '105657', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1607.780000000', 'plan_z': '2638.950000000', 'game_x': '4441.779785156', 'game_y': '0.819999993', 'game_z': '2420.949951172', 'angle_rad': '0.271049628', 'sx': '0.807777806', 'sy': '1.109318137', 'sz': '1.253448252', 'threshold_x': '4440.061503601', 'threshold_z': '2427.133300171', 'outward_x': '-0.267742891', 'outward_z': '0.963490397', 'shell_width': '13.441422697', 'shell_depth': '12.835310101', 'ground_storey_height': '4.145521879', 'upper_storey_height': '3.449979407', 'storeys': '3', 'door_width': '1.825577842', 'door_height': '3.041750332', 'door_local_x': '0.000000000', 'door_local_z': '6.417655050', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
