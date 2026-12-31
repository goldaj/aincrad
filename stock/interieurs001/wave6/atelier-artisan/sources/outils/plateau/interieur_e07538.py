"""E07538 — Écritoires et blocs d’encre ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E07538', 'entrance_id': '107538', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '906.840000000', 'plan_z': '2954.500000000', 'game_x': '3740.840087891', 'game_y': '0.423999995', 'game_z': '2736.500000000', 'angle_rad': '3.011565624', 'sx': '0.708333309', 'sy': '0.959671795', 'sz': '1.086206908', 'threshold_x': '3740.118994217', 'threshold_z': '2730.985567627', 'outward_x': '-0.129660944', 'outward_z': '-0.991558389', 'shell_width': '11.786666263', 'shell_depth': '11.122758738', 'ground_storey_height': '3.446181417', 'upper_storey_height': '2.984579284', 'storeys': '3', 'door_width': '1.600833278', 'door_height': '2.631420063', 'door_local_x': '0.000000000', 'door_local_z': '5.561379369', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
