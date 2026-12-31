"""E07421 — Atelier des classeurs de notes de marché ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E07421', 'entrance_id': '107421', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1445.790000000', 'plan_z': '2935.470000000', 'game_x': '4279.790039062', 'game_y': '0.450120002', 'game_z': '2717.469970703', 'angle_rad': '2.829876854', 'sx': '1.400000040', 'sy': '1.082401276', 'sz': '0.923275858', 'threshold_x': '4278.340252075', 'threshold_z': '2712.970606689', 'outward_x': '-0.306692200', 'outward_z': '-0.951808749', 'shell_width': '23.296000666', 'shell_depth': '9.454344787', 'ground_storey_height': '3.886902981', 'upper_storey_height': '3.366267967', 'storeys': '3', 'door_width': '3.164000090', 'door_height': '2.967944298', 'door_local_x': '0.000000000', 'door_local_z': '4.727172393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
