"""E06005 — Verrerie du matin ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E06005', 'entrance_id': '106005', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-1984.980000000', 'plan_z': '2695.170000000', 'game_x': '849.020019531', 'game_y': '0.750000000', 'game_z': '2477.169921875', 'angle_rad': '-0.226718273', 'sx': '1.149999951', 'sy': '1.100825310', 'sz': '1.181896573', 'threshold_x': '850.380239105', 'threshold_z': '2483.066375122', 'outward_x': '0.224780994', 'outward_z': '0.974409311', 'shell_width': '19.135999187', 'shell_depth': '12.102620904', 'ground_storey_height': '4.113784183', 'upper_storey_height': '3.423566713', 'storeys': '3', 'door_width': '2.598999890', 'door_height': '3.018462999', 'door_local_x': '0.000000000', 'door_local_z': '6.051310452', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=165
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
