"""E05845 — Maison-atelier de chandeliers à trois coupelles et barre transversale ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05845', 'entrance_id': '105845', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+09', 'plan_x': '1953.630000000', 'plan_z': '2669.980000000', 'game_x': '4787.629882812', 'game_y': '0.779999971', 'game_z': '2451.979980469', 'angle_rad': '-2.897246567', 'sx': '0.865555580', 'sy': '1.097637177', 'sz': '0.898275870', 'threshold_x': '4788.742523346', 'threshold_z': '2447.517423096', 'outward_x': '0.241921887', 'outward_z': '-0.970295728', 'shell_width': '14.402844859', 'shell_depth': '9.198344909', 'ground_storey_height': '3.941615101', 'upper_storey_height': '3.413651619', 'storeys': '3', 'door_width': '1.956155612', 'door_height': '3.009721138', 'door_local_x': '0.000000000', 'door_local_z': '4.599172454', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
