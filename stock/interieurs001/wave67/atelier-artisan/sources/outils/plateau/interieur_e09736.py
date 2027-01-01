"""E09736 — Maison-atelier de plateaux de collation avec deux bols ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09736', 'entrance_id': '109736', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+12', 'plan_x': '1727.660000000', 'plan_z': '3312.460000000', 'game_x': '4561.660156250', 'game_y': '-0.010000000', 'game_z': '3094.459960938', 'angle_rad': '0.481361811', 'sx': '0.842222244', 'sy': '1.036868453', 'sz': '1.223275825', 'threshold_x': '4558.760390930', 'threshold_z': '3100.011419067', 'outward_x': '-0.462986666', 'outward_z': '0.886365245', 'shell_width': '14.014578147', 'shell_depth': '12.526344443', 'ground_storey_height': '3.874777409', 'upper_storey_height': '3.224660889', 'storeys': '3', 'door_width': '1.903422272', 'door_height': '2.843093298', 'door_local_x': '0.000000000', 'door_local_z': '6.263172222', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=344
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
