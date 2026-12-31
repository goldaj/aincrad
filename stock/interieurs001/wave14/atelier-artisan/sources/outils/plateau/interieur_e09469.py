"""E09469 — Atelier des porte-verres à trois branches ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E09469', 'entrance_id': '109469', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-1975.340000000', 'plan_z': '3274.160000000', 'game_x': '858.659973145', 'game_y': '0.029999999', 'game_z': '3056.159912109', 'angle_rad': '-0.553094857', 'sx': '0.950555552', 'sy': '1.054056764', 'sz': '0.936206903', 'threshold_x': '861.178046265', 'threshold_z': '3060.238612061', 'outward_x': '0.525323163', 'outward_z': '0.850902800', 'shell_width': '15.817244385', 'shell_depth': '9.586758687', 'ground_storey_height': '4.035983348', 'upper_storey_height': '3.278116535', 'storeys': '2', 'door_width': '2.148255547', 'door_height': '2.890223646', 'door_local_x': '0.000000000', 'door_local_z': '4.793379343', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=357
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
