"""E08151 — Maison-atelier de préparation des brioches à quatre plis ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08151', 'entrance_id': '108151', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-619.950000000', 'plan_z': '3070.310000000', 'game_x': '2214.050048828', 'game_y': '0.289999992', 'game_z': '2852.310058594', 'angle_rad': '-2.732662015', 'sx': '1.191666679', 'sy': '1.098262191', 'sz': '0.882758601', 'threshold_x': '2215.847219391', 'threshold_z': '2848.163001404', 'outward_x': '0.397628366', 'outward_z': '-0.917546556', 'shell_width': '19.829333546', 'shell_depth': '9.039448073', 'ground_storey_height': '4.104205807', 'upper_storey_height': '3.415595413', 'storeys': '3', 'door_width': '2.693166696', 'door_height': '3.011434927', 'door_local_x': '0.000000000', 'door_local_z': '4.519724037', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
