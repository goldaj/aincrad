"""E09718 — Atelier des lampes à huile de lecture ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09718', 'entrance_id': '109718', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+12', 'plan_x': '1000.300000000', 'plan_z': '3308.920000000', 'game_x': '3834.300048828', 'game_y': '-0.010000000', 'game_z': '3090.919921875', 'angle_rad': '2.611710669', 'sx': '1.084999996', 'sy': '1.038067698', 'sz': '0.872413814', 'threshold_x': '3832.042408295', 'threshold_z': '3087.065704346', 'outward_x': '-0.505431513', 'outward_z': '-0.862866725', 'shell_width': '18.054399942', 'shell_depth': '8.933517458', 'ground_storey_height': '3.974761217', 'upper_storey_height': '3.228390542', 'storeys': '2', 'door_width': '2.452099992', 'door_height': '2.846381629', 'door_local_x': '0.000000000', 'door_local_z': '4.466758729', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
