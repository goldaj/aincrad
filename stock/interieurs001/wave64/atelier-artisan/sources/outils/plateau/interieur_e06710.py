"""E06710 — Maison-atelier de bourses à poignée à deux rubans latéraux ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E06710', 'entrance_id': '106710', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2109.730000000', 'plan_z': '2811.370000000', 'game_x': '724.270019531', 'game_y': '0.610000014', 'game_z': '2593.370117188', 'angle_rad': '-0.269478831', 'sx': '1.261666711', 'sy': '1.082584977', 'sz': '0.958620705', 'threshold_x': '725.576708832', 'threshold_z': '2598.101119385', 'outward_x': '0.266229113', 'outward_z': '0.963909778', 'shell_width': '20.994134077', 'shell_depth': '9.816276019', 'ground_storey_height': '3.887562653', 'upper_storey_height': '3.366839279', 'storeys': '3', 'door_width': '2.851366768', 'door_height': '2.968448007', 'door_local_x': '0.000000000', 'door_local_z': '4.908138009', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=116
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
