"""E08751 — Maison-atelier de pochettes à double rabat haut ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08751', 'entrance_id': '108751', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2532.530000000', 'plan_z': '3170.030000000', 'game_x': '5366.529785156', 'game_y': '0.159999996', 'game_z': '2952.030029297', 'angle_rad': '-2.580294797', 'sx': '0.821666683', 'sy': '1.078262329', 'sz': '1.207758627', 'threshold_x': '5369.821291199', 'threshold_z': '2946.795104980', 'outward_x': '0.532285366', 'outward_z': '-0.846564994', 'shell_width': '13.672533612', 'shell_depth': '12.367448343', 'ground_storey_height': '4.029466324', 'upper_storey_height': '3.353395844', 'storeys': '3', 'door_width': '1.856966705', 'door_height': '2.956595306', 'door_local_x': '0.000000000', 'door_local_z': '6.183724171', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
