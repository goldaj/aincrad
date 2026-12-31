"""E07268 — Couronnes de feuilles séchées ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07268', 'entrance_id': '107268', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1252.770000000', 'plan_z': '2910.840000000', 'game_x': '1581.229980469', 'game_y': '0.479999989', 'game_z': '2692.840087891', 'angle_rad': '-0.358839673', 'sx': '1.197222259', 'sy': '1.015071511', 'sz': '0.944827564', 'threshold_x': '1582.928858795', 'threshold_z': '2697.369479065', 'outward_x': '0.351188050', 'outward_z': '0.936304947', 'shell_width': '19.921778385', 'shell_depth': '9.675034259', 'ground_storey_height': '4.091753262', 'upper_storey_height': '3.156872400', 'storeys': '2', 'door_width': '2.705722305', 'door_height': '2.783326084', 'door_local_x': '0.000000000', 'door_local_z': '4.837517129', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
