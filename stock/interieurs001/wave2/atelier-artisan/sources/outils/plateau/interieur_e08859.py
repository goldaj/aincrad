"""E08859 — Nattes de chaume ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E08859', 'entrance_id': '108859', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+11', 'plan_x': '459.920000000', 'plan_z': '3186.350000000', 'game_x': '3293.919921875', 'game_y': '0.140000001', 'game_z': '2968.350097656', 'angle_rad': '0.253945411', 'sx': '0.961666646', 'sy': '1.044450283', 'sz': '1.135344883', 'threshold_x': '3292.459560852', 'threshold_z': '2973.976634521', 'outward_x': '-0.251224782', 'outward_z': '0.967928773', 'shell_width': '16.002132987', 'shell_depth': '11.625931604', 'ground_storey_height': '3.999200134', 'upper_storey_height': '3.248240380', 'storeys': '2', 'door_width': '2.173366620', 'door_height': '2.863882676', 'door_local_x': '0.000000000', 'door_local_z': '5.812965802', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
