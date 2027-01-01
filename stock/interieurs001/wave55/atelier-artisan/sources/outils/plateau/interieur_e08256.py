"""E08256 — Maison-atelier de pots en étagère miniature à niveau unique ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08256', 'entrance_id': '108256', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-1861.930000000', 'plan_z': '3089.290000000', 'game_x': '972.070007324', 'game_y': '0.259999990', 'game_z': '2871.290039062', 'angle_rad': '0.690103185', 'sx': '1.303333319', 'sy': '1.037233829', 'sz': '1.108620701', 'threshold_x': '968.456482849', 'threshold_z': '2875.667365112', 'outward_x': '-0.636616760', 'outward_z': '0.771180330', 'shell_width': '21.687466431', 'shell_depth': '11.352275979', 'ground_storey_height': '3.971568333', 'upper_storey_height': '3.225797210', 'storeys': '2', 'door_width': '2.945533301', 'door_height': '2.844095160', 'door_local_x': '0.000000000', 'door_local_z': '5.676137990', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
