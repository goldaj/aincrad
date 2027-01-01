"""E09707 — Maison-atelier de petits étendoirs à barre et tablette ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E09707', 'entrance_id': '109707', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+12', 'plan_x': '-1479.160000000', 'plan_z': '3307.560000000', 'game_x': '1354.839965820', 'game_y': '-0.010000000', 'game_z': '3089.560058594', 'angle_rad': '2.794795756', 'sx': '1.197222275', 'sy': '1.073817730', 'sz': '0.882758626', 'threshold_x': '1353.303769531', 'threshold_z': '3085.309410706', 'outward_x': '-0.339887147', 'outward_z': '-0.940466229', 'shell_width': '19.921778652', 'shell_depth': '9.039448326', 'ground_storey_height': '4.012856857', 'upper_storey_height': '3.339573140', 'storeys': '3', 'door_width': '2.705722341', 'door_height': '2.944408216', 'door_local_x': '0.000000000', 'door_local_z': '4.519724163', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
