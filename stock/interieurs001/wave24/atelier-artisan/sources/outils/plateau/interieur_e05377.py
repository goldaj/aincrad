"""E05377 — Maison-atelier des planchettes à poignée de côté ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05377', 'entrance_id': '105377', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-726.730000000', 'plan_z': '2593.360000000', 'game_x': '2107.270019531', 'game_y': '0.878560007', 'game_z': '2375.360107422', 'angle_rad': '0.360235933', 'sx': '0.757222245', 'sy': '1.098987103', 'sz': '1.110344808', 'threshold_x': '2105.266097260', 'threshold_z': '2380.680175781', 'outward_x': '-0.352495032', 'outward_z': '0.935813685', 'shell_width': '12.600178154', 'shell_depth': '11.369930839', 'ground_storey_height': '4.106914802', 'upper_storey_height': '3.417849889', 'storeys': '3', 'door_width': '1.711322273', 'door_height': '3.013422635', 'door_local_x': '0.000000000', 'door_local_z': '5.684965419', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
