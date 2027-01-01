"""E09436 — Maison-atelier de porte-linges à traverse basse en U ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E09436', 'entrance_id': '109436', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-1829.540000000', 'plan_z': '3270.250000000', 'game_x': '1004.460021973', 'game_y': '0.039999999', 'game_z': '3052.250000000', 'angle_rad': '-0.481536338', 'sx': '0.928888905', 'sy': '1.036972404', 'sz': '1.214655187', 'threshold_x': '1007.340314026', 'threshold_z': '3057.761833496', 'outward_x': '0.463141354', 'outward_z': '0.886284427', 'shell_width': '15.456711373', 'shell_depth': '12.438069111', 'ground_storey_height': '3.723767901', 'upper_storey_height': '3.224984175', 'storeys': '3', 'door_width': '2.099288924', 'door_height': '2.843378330', 'door_local_x': '0.000000000', 'door_local_z': '6.219034555', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=324
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
