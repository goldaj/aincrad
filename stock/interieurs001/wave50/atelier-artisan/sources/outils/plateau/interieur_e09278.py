"""E09278 — Maison-atelier de montage des boîtes à fil et pelotes sur deux côtés ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E09278', 'entrance_id': '109278', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1832.710000000', 'plan_z': '3247.890000000', 'game_x': '1001.289978027', 'game_y': '0.059999999', 'game_z': '3029.889892578', 'angle_rad': '2.623578921', 'sx': '1.092222205', 'sy': '0.942338228', 'sz': '1.046551736', 'threshold_x': '998.636764526', 'threshold_z': '3025.234538879', 'outward_x': '-0.495155438', 'outward_z': '-0.868804404', 'shell_width': '18.174577495', 'shell_depth': '10.716689777', 'ground_storey_height': '3.608213076', 'upper_storey_height': '2.930671890', 'storeys': '2', 'door_width': '2.468422184', 'door_height': '2.583891422', 'door_local_x': '0.000000000', 'door_local_z': '5.358344888', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
