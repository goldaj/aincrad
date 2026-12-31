"""E05153 — Poires et pommes sur plateaux ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E05153', 'entrance_id': '105153', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+10_+09', 'plan_x': '-78.440000000', 'plan_z': '2558.280000000', 'game_x': '2755.560058594', 'game_y': '0.919999957', 'game_z': '2340.280029297', 'angle_rad': '2.481509146', 'sx': '1.124444452', 'sy': '1.006520271', 'sz': '1.159482770', 'threshold_x': '2751.919866943', 'threshold_z': '2335.590503540', 'outward_x': '-0.613182820', 'outward_z': '-0.789941029', 'shell_width': '18.710755688', 'shell_depth': '11.873103567', 'ground_storey_height': '3.761366254', 'upper_storey_height': '3.130278044', 'storeys': '3', 'door_width': '2.541244462', 'door_height': '2.759878584', 'door_local_x': '0.000000000', 'door_local_z': '5.936551783', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=12
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
