"""E08424 — Maison-atelier de pots à trois feuilles en éventail sur tiges basses ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08424', 'entrance_id': '108424', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1837.210000000', 'plan_z': '3118.230000000', 'game_x': '4671.209960938', 'game_y': '0.219999999', 'game_z': '2900.229980469', 'angle_rad': '-2.744704773', 'sx': '1.152222211', 'sy': '1.086119413', 'sz': '1.252586207', 'threshold_x': '4673.688999329', 'threshold_z': '2894.315250244', 'outward_x': '0.386550009', 'outward_z': '-0.922268448', 'shell_width': '19.172977594', 'shell_depth': '12.826482756', 'ground_storey_height': '3.900254813', 'upper_storey_height': '3.377831376', 'storeys': '3', 'door_width': '2.604022197', 'door_height': '2.978139431', 'door_local_x': '0.000000000', 'door_local_z': '6.413241378', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=258
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
