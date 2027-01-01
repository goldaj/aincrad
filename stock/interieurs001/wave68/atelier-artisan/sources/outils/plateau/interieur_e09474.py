"""E09474 — Maison-atelier de broches à trois feuilles et perle ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09474', 'entrance_id': '109474', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2528.850000000', 'plan_z': '3274.620000000', 'game_x': '305.149993896', 'game_y': '0.029999999', 'game_z': '3056.620117188', 'angle_rad': '-2.538581416', 'sx': '0.728333358', 'sy': '1.021671534', 'sz': '1.007758649', 'threshold_x': '308.076203613', 'threshold_z': '3052.370405273', 'outward_x': '0.567125191', 'outward_z': '-0.823631603', 'shell_width': '12.119467070', 'shell_depth': '10.319448563', 'ground_storey_height': '3.817986521', 'upper_storey_height': '3.177398469', 'storeys': '3', 'door_width': '1.646033388', 'door_height': '2.801423345', 'door_local_x': '0.000000000', 'door_local_z': '5.159724281', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=329
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
