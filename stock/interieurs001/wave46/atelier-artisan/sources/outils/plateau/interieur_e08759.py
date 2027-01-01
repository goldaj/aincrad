"""E08759 — Maison-atelier de montage des sacoches à petit passant haut ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08759', 'entrance_id': '108759', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1097.510000000', 'plan_z': '3171.410000000', 'game_x': '1736.489990234', 'game_y': '0.159999996', 'game_z': '2953.409912109', 'angle_rad': '-2.611710715', 'sx': '1.031111120', 'sy': '1.110547185', 'sz': '1.038793086', 'threshold_x': '1739.178188477', 'threshold_z': '2948.820651245', 'outward_x': '0.505431474', 'outward_z': '-0.862866748', 'shell_width': '17.157689036', 'shell_depth': '10.637241197', 'ground_storey_height': '4.150114830', 'upper_storey_height': '3.453801745', 'storeys': '3', 'door_width': '2.330311131', 'door_height': '3.045120381', 'door_local_x': '0.000000000', 'door_local_z': '5.318620598', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
