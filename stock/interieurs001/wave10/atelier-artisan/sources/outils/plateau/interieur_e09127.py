"""E09127 — Atelier des petits mobiles à étoiles ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E09127', 'entrance_id': '109127', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2384.580000000', 'plan_z': '3226.200000000', 'game_x': '5218.580078125', 'game_y': '0.089999996', 'game_z': '3008.199951172', 'angle_rad': '0.654498452', 'sx': '0.839444425', 'sy': '1.116719961', 'sz': '1.081034454', 'threshold_x': '5215.210646667', 'threshold_z': '3012.591079712', 'outward_x': '-0.608761415', 'outward_z': '0.793353351', 'shell_width': '13.968355228', 'shell_depth': '11.069792808', 'ground_storey_height': '4.010141381', 'upper_storey_height': '3.472999079', 'storeys': '3', 'door_width': '1.897144400', 'door_height': '3.062046134', 'door_local_x': '0.000000000', 'door_local_z': '5.534896404', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
