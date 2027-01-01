"""E07373 — Atelier des linges de table enroulés en anneau ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E07373', 'entrance_id': '107373', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2425.090000000', 'plan_z': '2928.520000000', 'game_x': '5259.089843750', 'game_y': '0.459999979', 'game_z': '2710.520019531', 'angle_rad': '-2.897595636', 'sx': '0.962777794', 'sy': '1.031153440', 'sz': '0.943103439', 'threshold_x': '5260.256373978', 'threshold_z': '2705.834355164', 'outward_x': '0.241583172', 'outward_z': '-0.970380117', 'shell_width': '16.020622490', 'shell_depth': '9.657379218', 'ground_storey_height': '4.156579519', 'upper_storey_height': '3.206887200', 'storeys': '2', 'door_width': '2.175877814', 'door_height': '2.827422734', 'door_local_x': '0.000000000', 'door_local_z': '4.828689609', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
