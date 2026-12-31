"""E08356 — Atelier des petits moules de cuisine ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E08356', 'entrance_id': '108356', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1309.970000000', 'plan_z': '3107.220000000', 'game_x': '1524.030029297', 'game_y': '0.239999995', 'game_z': '2889.219970703', 'angle_rad': '-0.084823000', 'sx': '0.717222237', 'sy': '1.048489571', 'sz': '1.056896527', 'threshold_x': '1524.488482666', 'threshold_z': '2894.611825562', 'outward_x': '0.084721320', 'outward_z': '0.996404686', 'shell_width': '11.934578022', 'shell_depth': '10.822620442', 'ground_storey_height': '3.918205525', 'upper_storey_height': '3.260802565', 'storeys': '3', 'door_width': '1.620922255', 'door_height': '2.874958403', 'door_local_x': '0.000000000', 'door_local_z': '5.411310221', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
