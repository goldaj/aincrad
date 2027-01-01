"""E08959 — Maison-atelier de pendentifs à trois losanges ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08959', 'entrance_id': '108959', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '2010.520000000', 'plan_z': '3201.800000000', 'game_x': '4844.520019531', 'game_y': '0.119999997', 'game_z': '2983.800048828', 'angle_rad': '0.422544224', 'sx': '1.225000028', 'sy': '1.057275176', 'sz': '0.900862066', 'threshold_x': '4842.628550568', 'threshold_z': '2988.006794128', 'outward_x': '-0.410082233', 'outward_z': '0.912048552', 'shell_width': '20.384000471', 'shell_depth': '9.224827557', 'ground_storey_height': '3.951037333', 'upper_storey_height': '3.288125798', 'storeys': '3', 'door_width': '2.768500064', 'door_height': '2.899048533', 'door_local_x': '0.000000000', 'door_local_z': '4.612413778', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
