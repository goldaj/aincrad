"""E05754 — Maison-atelier de décoration des petites coupelles à deux pieds ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05754', 'entrance_id': '105754', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1682.450000000', 'plan_z': '2655.080000000', 'game_x': '1151.550048828', 'game_y': '0.799999952', 'game_z': '2437.080078125', 'angle_rad': '-2.564586828', 'sx': '0.723888895', 'sy': '0.943008006', 'sz': '1.198275873', 'threshold_x': '1154.896889648', 'threshold_z': '2431.938191528', 'outward_x': '0.545516969', 'outward_z': '-0.838099777', 'shell_width': '12.045511220', 'shell_depth': '12.270344942', 'ground_storey_height': '3.801265271', 'upper_storey_height': '2.932754897', 'storeys': '2', 'door_width': '1.635988904', 'door_height': '2.585727951', 'door_local_x': '0.000000000', 'door_local_z': '6.135172471', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
