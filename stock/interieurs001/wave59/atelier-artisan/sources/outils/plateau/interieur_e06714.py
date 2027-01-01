"""E06714 — Maison-atelier de cahiers à fermoir et deux signets ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E06714', 'entrance_id': '106714', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+10', 'plan_x': '721.880000000', 'plan_z': '2812.000000000', 'game_x': '3555.879882812', 'game_y': '0.610000014', 'game_z': '2594.000000000', 'angle_rad': '2.628465868', 'sx': '1.013888893', 'sy': '0.946776271', 'sz': '1.177586176', 'threshold_x': '3552.920105591', 'threshold_z': '2588.747241821', 'outward_x': '-0.490903741', 'outward_z': '-0.871213818', 'shell_width': '16.871111179', 'shell_depth': '12.058482440', 'ground_storey_height': '3.399873589', 'upper_storey_height': '2.944474202', 'storeys': '3', 'door_width': '2.291388898', 'door_height': '2.596060535', 'door_local_x': '0.000000000', 'door_local_z': '6.029241220', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=153
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
