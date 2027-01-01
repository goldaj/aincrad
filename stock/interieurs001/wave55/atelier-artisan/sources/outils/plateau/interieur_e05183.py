"""E05183 — Maison-atelier de coffrets à poignée ronde ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E05183', 'entrance_id': '105183', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-633.890000000', 'plan_z': '2563.060000000', 'game_x': '2200.110107422', 'game_y': '0.919759929', 'game_z': '2345.060058594', 'angle_rad': '0.667762969', 'sx': '1.438888912', 'sy': '0.964651167', 'sz': '1.129310351', 'threshold_x': '2196.529671021', 'threshold_z': '2349.600190430', 'outward_x': '-0.619231002', 'outward_z': '0.785208868', 'shell_width': '23.943111492', 'shell_depth': '11.564137998', 'ground_storey_height': '3.604901413', 'upper_storey_height': '3.000065131', 'storeys': '3', 'door_width': '3.251888941', 'door_height': '2.645073501', 'door_local_x': '0.000000000', 'door_local_z': '5.782068999', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=53
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
