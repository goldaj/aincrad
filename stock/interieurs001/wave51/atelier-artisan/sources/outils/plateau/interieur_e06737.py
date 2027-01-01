"""E06737 — Maison-atelier de carnets de croquis à fermeture transversale ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06737', 'entrance_id': '106737', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+10', 'plan_x': '-746.650000000', 'plan_z': '2815.800000000', 'game_x': '2087.350097656', 'game_y': '0.599999964', 'game_z': '2597.800048828', 'angle_rad': '-2.723237224', 'sx': '1.199999976', 'sy': '1.085895658', 'sz': '1.250862058', 'threshold_x': '2089.951943665', 'threshold_z': '2591.947962646', 'outward_x': '0.406258263', 'outward_z': '-0.913758296', 'shell_width': '19.967999604', 'shell_depth': '12.808827476', 'ground_storey_height': '4.057992072', 'upper_storey_height': '3.377135495', 'storeys': '3', 'door_width': '2.711999946', 'door_height': '2.977525893', 'door_local_x': '0.000000000', 'door_local_z': '6.404413738', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
