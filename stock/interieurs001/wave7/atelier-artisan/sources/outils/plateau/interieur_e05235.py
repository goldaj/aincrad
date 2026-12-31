"""E05235 — Feuilles de laurier des cuisines ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E05235', 'entrance_id': '105235', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+09', 'plan_x': '2268.980000000', 'plan_z': '2570.980000000', 'game_x': '5102.979980469', 'game_y': '0.908079982', 'game_z': '2352.979980469', 'angle_rad': '0.172438537', 'sx': '1.364444411', 'sy': '1.032152534', 'sz': '1.259482755', 'threshold_x': '5101.873504257', 'threshold_z': '2359.332895508', 'outward_x': '-0.171585229', 'outward_z': '0.985169280', 'shell_width': '22.704355000', 'shell_depth': '12.897103411', 'ground_storey_height': '3.952112051', 'upper_storey_height': '3.209994379', 'storeys': '2', 'door_width': '3.083644369', 'door_height': '2.830162247', 'door_local_x': '0.000000000', 'door_local_z': '6.448551706', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
