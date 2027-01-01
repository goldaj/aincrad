"""E05034 — Maison-atelier de montage de petits métiers de reliure à deux vis ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05034', 'entrance_id': '105034', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1712.980000000', 'plan_z': '2540.400000000', 'game_x': '1121.020019531', 'game_y': '0.939999998', 'game_z': '2322.399902344', 'angle_rad': '0.654672998', 'sx': '1.028333321', 'sy': '0.991691589', 'sz': '1.251724143', 'threshold_x': '1117.117685242', 'threshold_z': '2327.483686218', 'outward_x': '-0.608899883', 'outward_z': '0.793247082', 'shell_width': '17.111466460', 'shell_depth': '12.817655229', 'ground_storey_height': '3.705951469', 'upper_storey_height': '3.084160843', 'storeys': '3', 'door_width': '2.324033305', 'door_height': '2.719218338', 'door_local_x': '0.000000000', 'door_local_z': '6.408827614', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=87
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
