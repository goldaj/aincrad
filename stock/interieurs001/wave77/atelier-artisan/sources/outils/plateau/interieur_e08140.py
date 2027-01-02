"""E08140 — Maison-atelier de cadres de tissage à deux points horizontaux et frange ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E08140', 'entrance_id': '108140', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1926.900000000', 'plan_z': '3068.050000000', 'game_x': '907.099975586', 'game_y': '0.289999992', 'game_z': '2850.050048828', 'angle_rad': '0.643328396', 'sx': '1.406111094', 'sy': '1.124229789', 'sz': '0.908620693', 'threshold_x': '904.309335632', 'threshold_z': '2853.772241211', 'outward_x': '-0.599861821', 'outward_z': '0.800103616', 'shell_width': '23.397688612', 'shell_depth': '9.304275896', 'ground_storey_height': '4.037109172', 'upper_storey_height': '3.496354643', 'storeys': '3', 'door_width': '3.177811073', 'door_height': '3.082638081', 'door_local_x': '0.000000000', 'door_local_z': '4.652137948', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=199
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
