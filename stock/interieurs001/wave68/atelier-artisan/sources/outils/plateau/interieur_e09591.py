"""E09591 — Maison-atelier de porte-linges à deux tablettes fines ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09591', 'entrance_id': '109591', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+12', 'plan_x': '-1729.240000000', 'plan_z': '3291.520000000', 'game_x': '1104.760009766', 'game_y': '0.010000000', 'game_z': '3073.520019531', 'angle_rad': '-3.013310952', 'sx': '1.172777754', 'sy': '1.095392942', 'sz': '0.974137911', 'threshold_x': '1105.398072433', 'threshold_z': '3068.573415527', 'outward_x': '0.127930153', 'outward_z': '-0.991783180', 'shell_width': '19.515021834', 'shell_depth': '9.975172207', 'ground_storey_height': '3.933556056', 'upper_storey_height': '3.406672051', 'storeys': '3', 'door_width': '2.650477725', 'door_height': '3.003567448', 'door_local_x': '0.000000000', 'door_local_z': '4.987586103', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=382
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
