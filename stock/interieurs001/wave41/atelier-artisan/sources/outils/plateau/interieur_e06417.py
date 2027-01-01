"""E06417 — Maison-atelier de confection des bobines à joue percée ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E06417', 'entrance_id': '106417', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+09', 'plan_x': '-1251.770000000', 'plan_z': '2764.040000000', 'game_x': '1582.229980469', 'game_y': '0.665839970', 'game_z': '2546.040039062', 'angle_rad': '0.493230073', 'sx': '1.344444428', 'sy': '0.996816695', 'sz': '1.264655168', 'threshold_x': '1579.164223938', 'threshold_z': '2551.743302002', 'outward_x': '-0.473473428', 'outward_z': '0.880808102', 'shell_width': '22.371555275', 'shell_depth': '12.950068921', 'ground_storey_height': '3.816811124', 'upper_storey_height': '3.100099921', 'storeys': '2', 'door_width': '3.038444406', 'door_height': '2.733271377', 'door_local_x': '0.000000000', 'door_local_z': '6.475034460', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=125
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
