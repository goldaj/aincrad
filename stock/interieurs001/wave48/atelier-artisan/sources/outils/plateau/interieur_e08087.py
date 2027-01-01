"""E08087 — Maison-atelier de préparation des pots à feuilles ovales étagées ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08087', 'entrance_id': '108087', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1075.030000000', 'plan_z': '3060.240000000', 'game_x': '1758.969970703', 'game_y': '0.299999982', 'game_z': '2842.239990234', 'angle_rad': '-0.029845131', 'sx': '0.758333316', 'sy': '1.092553854', 'sz': '1.051724189', 'threshold_x': '1759.130657730', 'threshold_z': '2847.622420044', 'outward_x': '0.029840701', 'outward_z': '0.999554667', 'shell_width': '12.618666382', 'shell_depth': '10.769655700', 'ground_storey_height': '3.923360890', 'upper_storey_height': '3.397842486', 'storeys': '3', 'door_width': '1.713833295', 'door_height': '2.995782668', 'door_local_x': '0.000000000', 'door_local_z': '5.384827850', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
