"""E06419 — Maison-atelier de vases à anse en boucle ouverte ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06419', 'entrance_id': '106419', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-1990.900000000', 'plan_z': '2764.520000000', 'game_x': '843.099975586', 'game_y': '0.663919985', 'game_z': '2546.520019531', 'angle_rad': '2.957809481', 'sx': '0.973333346', 'sy': '1.096157670', 'sz': '0.941379338', 'threshold_x': '842.219144211', 'threshold_z': '2541.781326904', 'outward_x': '-0.182750334', 'outward_z': '-0.983159354', 'shell_width': '16.196266873', 'shell_depth': '9.639724420', 'ground_storey_height': '4.096341213', 'upper_storey_height': '3.409050354', 'storeys': '3', 'door_width': '2.199733361', 'door_height': '3.005664331', 'door_local_x': '0.000000000', 'door_local_z': '4.819862210', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
