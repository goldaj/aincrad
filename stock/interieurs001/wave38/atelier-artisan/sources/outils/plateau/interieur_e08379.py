"""E08379 — Maison-atelier de préparation des petites galettes à lisière colorée ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08379', 'entrance_id': '108379', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1726.150000000', 'plan_z': '3110.840000000', 'game_x': '1107.849975586', 'game_y': '0.238639995', 'game_z': '2892.840087891', 'angle_rad': '0.700051558', 'sx': '1.053888862', 'sy': '1.004638672', 'sz': '1.219827559', 'threshold_x': '1103.826256714', 'threshold_z': '2897.616715393', 'outward_x': '-0.644257120', 'outward_z': '0.764808972', 'shell_width': '17.536710672', 'shell_depth': '12.491034202', 'ground_storey_height': '4.049698486', 'upper_storey_height': '3.124426270', 'storeys': '2', 'door_width': '2.381788829', 'door_height': '2.754719238', 'door_local_x': '0.000000000', 'door_local_z': '6.245517101', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
