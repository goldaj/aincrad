"""E09239 — Atelier des petites chaînettes de feuilles ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E09239', 'entrance_id': '109239', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1721.810000000', 'plan_z': '3241.830000000', 'game_x': '4555.810058594', 'game_y': '0.070000000', 'game_z': '3023.830078125', 'angle_rad': '0.386066813', 'sx': '1.069444453', 'sy': '1.011135817', 'sz': '0.875000001', 'threshold_x': '4554.123125153', 'threshold_z': '3027.980337830', 'outward_x': '-0.376547643', 'outward_z': '0.926397254', 'shell_width': '17.795555701', 'shell_depth': '8.960000011', 'ground_storey_height': '4.075888477', 'upper_storey_height': '3.144632390', 'storeys': '2', 'door_width': '2.416944464', 'door_height': '2.772534409', 'door_local_x': '0.000000000', 'door_local_z': '4.480000006', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=310
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
