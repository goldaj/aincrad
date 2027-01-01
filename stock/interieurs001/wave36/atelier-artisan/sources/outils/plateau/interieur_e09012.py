"""E09012 — Maison-atelier de montage de petites boîtes de cuir à poignée centrale ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09012', 'entrance_id': '109012', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-813.260000000', 'plan_z': '3209.640000000', 'game_x': '2020.739990234', 'game_y': '0.109999999', 'game_z': '2991.639892578', 'angle_rad': '-2.789908805', 'sx': '0.928888905', 'sy': '1.075089693', 'sz': '0.903448266', 'threshold_x': '2022.333431702', 'threshold_z': '2987.297355347', 'outward_x': '0.344479082', 'outward_z': '-0.938793994', 'shell_width': '15.456711377', 'shell_depth': '9.251310246', 'ground_storey_height': '3.860647088', 'upper_storey_height': '3.343528945', 'storeys': '3', 'door_width': '2.099288925', 'door_height': '2.947895938', 'door_local_x': '0.000000000', 'door_local_z': '4.625655123', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
