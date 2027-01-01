"""E08701 — Maison-atelier de pains ovales à quatre entailles courtes ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E08701', 'entrance_id': '108701', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1924.530000000', 'plan_z': '3162.300000000', 'game_x': '4758.529785156', 'game_y': '0.170000002', 'game_z': '2944.300048828', 'angle_rad': '-2.723760827', 'sx': '1.378888860', 'sy': '1.091734171', 'sz': '0.943103458', 'threshold_x': '4760.489169617', 'threshold_z': '2939.886766968', 'outward_x': '0.405779761', 'outward_z': '-0.913970889', 'shell_width': '22.944710637', 'shell_depth': '9.657379405', 'ground_storey_height': '4.079810597', 'upper_storey_height': '3.395293272', 'storeys': '3', 'door_width': '3.116288824', 'door_height': '2.993535097', 'door_local_x': '0.000000000', 'door_local_z': '4.828689702', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
